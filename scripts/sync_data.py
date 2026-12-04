#!/usr/bin/env python3
"""Keep the paper's core AvaBench results in avabench/.

The full AvaBench-Project records take about 12 GB. The paper needs a small part of them:
the per-interaction case tables, the task data, the validation reports, the analysis tables
and the Stage 3 summaries. This script copies that part verbatim into avabench/, under the
same relative paths, and writes two derived files (see derived_files). The figure and table
scripts in figures/src read avabench/ by default, so every generated output of the paper can
be rebuilt from this repository alone.

  python3 scripts/sync_data.py           refresh avabench/ from the source project
  python3 scripts/sync_data.py --check   exit 1 if avabench/ is out of date (2 if no source)
  python3 scripts/sync_data.py --verify  check avabench/ against its MANIFEST (no source needed)

The source is $AVABENCH_ROOT, or ../AvaBench-Project next to this repository.
Standard library only.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO = Path(__file__).resolve().parents[1]
SNAP = REPO / "avabench"
MANIFEST = "MANIFEST.sha256"
PROVENANCE = "PROVENANCE.json"
HAND_WRITTEN = {"README.md"}  # kept in avabench/, never synced

BEHAVIOR_MODELS = ["deepseek-v4.1-flash", "glm-5.3", "qwen3.5-27b", "gpt-6-luna", "claude-haiku-5-5"]
FAMILIES = ["structural_l4", "structural", "semantic"]
SUITE_DATA = {"l4": "data/structural_l4", "l3": "data/structural", "semantic": "data/semantic"}
STAGE3_MODELS = ["qwen3.5-27b", "qwen3-8b"]
S3 = "outputs/stage3_records"

# Verbatim copies, by path relative to the AvaBench-Project root.
COPY: List[str] = [
    "data/README.md",
    "data/semantic/queries.json",
    "data/semantic/registry.json",
    "data/structural/queries.json",
    "data/structural/registry.json",
    "data/structural_l4/queries.json",
    "data/structural_l4/registry.json",
    "data/structural_l4/certifications.json",
    "data/structural_l4/experiment_tasks.json",
    "outputs/validation/README.md",
    "outputs/validation/l3_validation/report.json",
    "outputs/validation/l4_validation/report.json",
    "outputs/revision_full/ANALYSIS.md",
    "outputs/revision_full/analysis/revision_compare.md",
    *[f"outputs/revision_full/{m}/{f}_cases.csv" for m in BEHAVIOR_MODELS for f in FAMILIES],
    "results/revision/README.md",
    "results/revision/condition_summary.csv",
    "results/revision/contrasts.csv",
    "results/revision/decoy_exposure.csv",
    "results/revision/recovery_usage.csv",
    f"{S3}/00_inputs/README.md",
    f"{S3}/10_features/README.md",
    *[f"{S3}/10_features/{m}/{p}" for m in STAGE3_MODELS
      for p in ("t1_summary.md", "directions/layer_report.csv", "selection/selection.json")],
    f"{S3}/20_matched/README.md",
    *[f"{S3}/20_matched/{m}/{p}" for m in STAGE3_MODELS
      for p in ("summary/matched_summary.json", "summary/matched_summary.md", "t4_closed_loop/matched_rollouts.csv")],
]

# Checksum lists kept by the source project; copies they cover must match them.
SOURCE_MANIFESTS = {
    "outputs/revision_full/": "outputs/revision_full/MANIFEST.sha256",
    f"{S3}/": f"{S3}/MANIFEST.sha256",
}

# Text that must not leave the source project: local paths, hosts, endpoints and keys.
SENSITIVE = re.compile(
    rb"/Users/|/home/|/root/|https?://|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"
    rb"|\b(?:[a-z0-9-]+\.)+(?:com|cn|org|net|app|io|ai|dev)\b|\bsk-[A-Za-z0-9_-]{16,}|api[_-]?key",
    re.IGNORECASE,
)
PROTOCOL_DROP = {"endpoint_host"}  # provider hosts are not needed to read the results


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_source(arg: Optional[str]) -> Optional[Path]:
    cand = Path(arg or os.environ.get("AVABENCH_ROOT") or REPO.parent / "AvaBench-Project").expanduser()
    return cand.resolve() if (cand / "outputs").is_dir() and (cand / "data").is_dir() else None


def load_source_manifests(src: Path) -> Dict[str, Tuple[str, str]]:
    """source-relative path -> (sha256, manifest that lists it)."""
    listed: Dict[str, Tuple[str, str]] = {}
    for prefix, manifest in SOURCE_MANIFESTS.items():
        path = src / manifest
        if not path.exists():
            continue
        for line in path.read_text().splitlines():
            if not line.strip():
                continue
            digest, rel = line.split(None, 1)
            rel = rel.strip()
            rel = rel[2:] if rel.startswith("./") else rel
            listed[prefix + rel] = (digest, manifest)
    return listed


def check_sensitive(rel: str, data: bytes) -> None:
    m = SENSITIVE.search(data)
    if m:
        sys.exit("refusing to sync %s: it contains %r (local path, host, endpoint or key)"
                 % (rel, m.group(0).decode(errors="replace")))


def projection_extract(src: Path, model: str) -> Tuple[str, bytes, Dict]:
    """Rows of the Stage 3 projection table at the selected layer (one of 64 or 36 layers)."""
    selection = src / S3 / f"10_features/{model}/selection/selection.json"
    layer = int(json.loads(selection.read_text())["selected_layer"])
    full = src / S3 / f"10_features/{model}/directions/projections.csv"
    out = io.BytesIO()
    with open(full, "rb") as f:
        header = f.readline()
        cols = header.decode().rstrip("\r\n").split(",")
        li, target = cols.index("layer"), str(layer).encode()
        out.write(header)
        for line in f:
            fields = line.rstrip(b"\r\n").split(b",")
            if len(fields) != len(cols):
                sys.exit("unexpected quoting in %s; extend projection_extract" % full)
            if fields[li] == target:
                out.write(line)
    rel = f"{S3}/10_features/{model}/directions/projections_layer{layer}.csv"
    meta = {"derived_from": {str(full.relative_to(src)): sha256_file(full),
                             str(selection.relative_to(src)): sha256_file(selection)},
            "rule": f"rows of projections.csv with layer == {layer} (selected_layer in selection.json)"}
    return rel, out.getvalue(), meta


def scrub(obj):
    if isinstance(obj, dict):
        return {k: scrub(v) for k, v in obj.items() if k not in PROTOCOL_DROP}
    if isinstance(obj, list):
        return [scrub(v) for v in obj]
    return obj


def protocols(src: Path) -> Tuple[str, bytes, Dict, List[str]]:
    """Run protocols of every model and family, without provider endpoints; checks data hashes."""
    merged, used, checks = {}, {}, []
    for m in BEHAVIOR_MODELS:
        for fam in FAMILIES:
            path = src / f"outputs/revision_full/{m}/{fam}_protocol.json"
            record = json.loads(path.read_text())
            used[str(path.relative_to(src))] = sha256_file(path)
            merged.setdefault(m, {})[fam] = scrub(record)
            proto = record["protocol"]
            for name, digest in sorted(proto.get("data_sha256", {}).items()):
                data_file = src / SUITE_DATA[proto["suite"]] / name
                if not data_file.exists() or sha256_file(data_file) != digest:
                    sys.exit("records/data mismatch: %s expects %s/%s with sha256 %s"
                             % (path.relative_to(src), SUITE_DATA[proto["suite"]], name, digest[:12]))
    for suite, folder in sorted(SUITE_DATA.items()):
        names = sorted({n for m in BEHAVIOR_MODELS for f in FAMILIES
                        for n in merged[m][f]["protocol"].get("data_sha256", {})
                        if merged[m][f]["protocol"]["suite"] == suite})
        digests = ", ".join("%s %s" % (n, sha256_file(src / folder / n)[:8]) for n in names)
        checks.append("all %d models ran the %s suite on %s (%s)" % (len(BEHAVIOR_MODELS), suite, folder, digests))
    data = (json.dumps(merged, indent=1, sort_keys=True) + "\n").encode()
    rel = "outputs/revision_full/protocols.json"
    meta = {"derived_from": used, "rule": "<model>/<family>_protocol.json of every model, without endpoint_host"}
    return rel, data, meta, checks


def build_plan(src: Path) -> Tuple[Dict[str, Tuple[Optional[Path], Optional[bytes]]], Dict]:
    """Every managed snapshot file -> (source path, None) for copies or (None, bytes) for generated ones."""
    plan: Dict[str, Tuple[Optional[Path], Optional[bytes]]] = {}
    files: Dict[str, Dict] = {}
    listed = load_source_manifests(src)
    for rel in COPY:
        path = src / rel
        if not path.exists():
            sys.exit("missing in source: %s" % rel)
        data = path.read_bytes()
        check_sensitive(rel, data)
        digest = sha256_bytes(data)
        entry = {"sha256": digest, "copy_of": rel}
        if rel in listed:
            if listed[rel][0] != digest:
                sys.exit("%s does not match %s; verify the source records first" % (rel, listed[rel][1]))
            entry["listed_in"] = listed[rel][1]
        plan[rel] = (path, None)
        files[rel] = entry
    derived = [projection_extract(src, m) for m in STAGE3_MODELS]
    proto_rel, proto_data, proto_meta, checks = protocols(src)
    derived.append((proto_rel, proto_data, proto_meta))
    for rel, data, meta in derived:
        check_sensitive(rel, data)
        plan[rel] = (None, data)
        files[rel] = {"sha256": sha256_bytes(data), **meta}
    provenance = {
        "about": "Core AvaBench results used by the paper; see README.md. Copies are verbatim; "
                 "derived files state their rule and inputs. Hashes are SHA-256.",
        "checks": checks,
        "files": dict(sorted(files.items())),
    }
    plan[PROVENANCE] = (None, (json.dumps(provenance, indent=1) + "\n").encode())
    return plan, provenance


def manifest_text(entries: Dict[str, str]) -> bytes:
    return "".join("%s  %s\n" % (entries[k], k) for k in sorted(entries)).encode()


def snapshot_files() -> List[str]:
    out = []
    for dirpath, _, names in os.walk(SNAP):
        for n in names:
            rel = os.path.relpath(os.path.join(dirpath, n), SNAP).replace(os.sep, "/")
            if n != ".DS_Store":
                out.append(rel)
    return sorted(out)


def verify() -> List[str]:
    """Problems found when checking avabench/ against its own MANIFEST."""
    path = SNAP / MANIFEST
    if not path.exists():
        return ["avabench/%s is missing" % MANIFEST]
    problems, listed = [], {}
    for line in path.read_text().splitlines():
        digest, rel = line.split(None, 1)
        listed[rel.strip()] = digest
    for rel, digest in listed.items():
        f = SNAP / rel
        if not f.exists():
            problems.append("missing: avabench/%s" % rel)
        elif sha256_file(f) != digest:
            problems.append("modified: avabench/%s" % rel)
    for rel in snapshot_files():
        if rel != MANIFEST and rel not in listed:
            problems.append("not in MANIFEST: avabench/%s" % rel)
    return problems


def expected_digests(plan) -> Dict[str, str]:
    out = {}
    for rel, (path, data) in plan.items():
        out[rel] = sha256_file(path) if path is not None else sha256_bytes(data)
    for rel in HAND_WRITTEN:
        if (SNAP / rel).exists():
            out[rel] = sha256_file(SNAP / rel)
    return out


def write_atomic(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, dest)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", help="AvaBench-Project root (default: $AVABENCH_ROOT or ../AvaBench-Project)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="report whether avabench/ is up to date")
    mode.add_argument("--verify", action="store_true", help="check avabench/ against its MANIFEST only")
    a = ap.parse_args()

    if a.verify:
        problems = verify()
        for p in problems:
            print("  " + p)
        print("avabench/: %s" % ("MANIFEST mismatch" if problems else "matches MANIFEST"))
        return 1 if problems else 0

    src = find_source(a.source)
    if src is None:
        print("AvaBench-Project not found (set AVABENCH_ROOT); skipped the source comparison")
        return 2

    plan, _ = build_plan(src)
    want = expected_digests(plan)
    want_manifest = manifest_text(want)
    have = {rel: sha256_file(SNAP / rel) for rel in snapshot_files() if rel != MANIFEST}
    stale = sorted(r for r in want if have.get(r) != want[r])
    extra = sorted(r for r in have if r not in want)
    manifest_ok = (SNAP / MANIFEST).exists() and (SNAP / MANIFEST).read_bytes() == want_manifest

    if a.check:
        for r in stale:
            print("  out of date: avabench/%s" % r)
        for r in extra:
            print("  not from source: avabench/%s" % r)
        if not manifest_ok and not stale and not extra:
            print("  MANIFEST out of date")
        ok = not stale and not extra and manifest_ok
        print("avabench/: %s (source %s)" % ("up to date" if ok else "OUT OF DATE", src))
        return 0 if ok else 1

    for rel in stale:
        path, data = plan[rel]
        write_atomic(SNAP / rel, path.read_bytes() if path is not None else data)
    for rel in extra:
        (SNAP / rel).unlink()
    for dirpath, dirnames, filenames in sorted(os.walk(SNAP), reverse=True):
        if dirpath != str(SNAP) and not os.listdir(dirpath):
            os.rmdir(dirpath)
    write_atomic(SNAP / MANIFEST, want_manifest)
    size = sum((SNAP / r).stat().st_size for r in snapshot_files())
    print("avabench/: %d files, %.1f MB; updated %d, removed %d (source %s)"
          % (len(snapshot_files()), size / 1e6, len(stale), len(extra), src))
    for rel in stale:
        print("  updated: avabench/%s" % rel)
    for rel in extra:
        print("  removed: avabench/%s" % rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
