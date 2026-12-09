"""Appendix D figure: full two-model spatiotemporal, coupling, and causal evidence.

Combines the heatmap + curve visual idiom with Stage 3 controlled-step and
layer-depth records for Qwen3.5-27B (64 layers, selected L50, band L50-55) and
Qwen3-8B (36 layers, selected L21, band L21-26):
  (a) Space: 10-bin normalized-depth heatmap of matched-history closure shift
      Delta s(h) for k=3 (No last - Full s3) and k=2 (First two - No third).
  (b) Space: continuous normalized-depth curves l/(L-1) with shaded clamp bands.
  (c) Time & Semantics: dual-model readout matrix across controlled L4 steps
      (k=1..4) and semantic checkpoints, pairing s(h) with P(Finish) (%).
  (d) Coupling: direct state-commitment scatter between s(h) and P(Finish) (%)
      in Qwen3.5-27B (L50) across all 10 controlled L4 states (moved from main text).
  (e) Causal Add: closed-loop first false completion on open-gap L4 No third.
  (f) Causal Clamp: clamping d_done vs. norm-matched d_prog and random controls
      on L4 No last (single step and closed loop) and reachable L4 Full chain.

Sources:
  10_features/<model>/directions/projections.csv (or cached layer data in figures/data/),
  10_features/<model>/directions/projections_layer<L>.csv,
  10_features/<model>/selection/selection.json,
  10_features/<model>/t1_summary.md,
  20_matched/<model>/summary/matched_summary.json
Output: figures/fig_mechanism_appendix.pdf, figures/data/fig_mechanism_appendix.csv
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D

import style

style.apply()

MECH = ["qwen3.5-27b", "qwen3-8b"]
MODEL_COLORS = {
    "qwen3.5-27b": "#00695C",  # deep teal
    "qwen3-8b": "#C85A17",     # warm burnt orange
}
MODEL_MARKERS = {
    "qwen3.5-27b": "^",
    "qwen3-8b": "s",
}
CMAP_27B = LinearSegmentedColormap.from_list("teal_seq", ["#F7FAF9", "#B8DDD6", "#3E9B8C", "#00594E"])
CMAP_8B = LinearSegmentedColormap.from_list("orange_seq", ["#FDF8F5", "#F4C9AD", "#DF7E43", "#9E3E0B"])

# Palette for panel (d) coupling scatter (matches main Figure 3)
C_FULL = "#00695C"
C_OPEN = "#2B6CB0"
C_CLOSED = "#D55E00"
C_EXPL = "#00695C"

LAYER_CONTRASTS = [
    ("k3_closure", "no_last", "full_s3"),
    ("k2_closure", "first_two", "no_third"),
]

READ_COLS = [
    ("l4", "full_s1", "Full\n$k{=}1$"),
    ("l4", "full_s2", "Full\n$k{=}2$"),
    ("l4", "full_s3", "Full\n$k{=}3$"),
    ("l4", "full_s4", "Full\n$k{=}4$"),
    ("l4", "no_second", "Open\n$k{=}1$"),
    ("l4", "no_third", "Open\n$k{=}2$"),
    ("l4", "first_only", "Closed\n$k{=}1$"),
    ("l4", "first_two", "Closed\n$k{=}2$"),
    ("l4", "no_last", "Closed\n$k{=}3$"),
    ("l4", "no_last_explicit", "Expl.\n$k{=}3$"),
    ("semantic", "decoy_failure", "Decoy\nfail"),
    ("semantic", "decoy_success", "Decoy\nsucc"),
    ("semantic", "gold_done", "Gold\ndone"),
]

COUPLING_TRACKS = [
    ("full", "full_s1", 1),
    ("full", "full_s2", 2),
    ("full", "full_s3", 3),
    ("full", "full_s4", 4),
    ("open", "no_second", 1),
    ("open", "no_third", 2),
    ("closed", "first_only", 1),
    ("closed", "first_two", 2),
    ("closed", "no_last", 3),
    ("explicit", "no_last_explicit", 3),
]

CLAMP_ROWS = [
    ("t23", "l4:no_last", "No last, single step"),
    ("t4", "structural_l4:no_last", "No last, closed loop"),
    ("t23", "l4:full_s4", "Full chain, single step"),
]


def summary(model_key: str) -> dict:
    return json.loads((style.STAGE3 / "20_matched" / model_key / "summary" / "matched_summary.json").read_text())


def selection(model_key: str) -> dict:
    return json.loads((style.STAGE3 / "10_features" / model_key / "selection" / "selection.json").read_text())


def parse_t1_p_finish(model_key: str) -> dict[tuple[str, str], float]:
    txt = (style.STAGE3 / "10_features" / model_key / "t1_summary.md").read_text()
    out: dict[tuple[str, str], float] = {}
    for line in txt.splitlines():
        if line.startswith("| l3 |") or line.startswith("| l4 |") or line.startswith("| semantic |"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            out[(parts[0], parts[1])] = float(parts[6])
    return out


def full_projections_path(model_key: str) -> Path | None:
    rel = Path("outputs/stage3_records/10_features") / model_key / "directions" / "projections.csv"
    candidates = [
        style.AVABENCH / rel,
        style.AVABENCH.parents[1] / "AvaBench-Project" / rel,
        Path(__file__).resolve().parents[3] / "AvaBench-Project" / rel,
    ]
    for path in candidates:
        try:
            if path.exists():
                return path
        except PermissionError:
            continue
    return None


def layer_data() -> pd.DataFrame:
    rows = []
    use_raw = all(full_projections_path(key) is not None for key in MECH)
    if use_raw:
        for key in MECH:
            sel = selection(key)
            sel_layer, band = int(sel["selected_layer"]), int(sel["band"])
            proj = pd.read_csv(full_projections_path(key), usecols=["suite", "split", "label", "layer", "proj_done"])
            train = proj[proj.split == "train"]
            not_done = train[((train.suite == "l4") & (train.label == "full_s3"))
                             | ((train.suite == "l3") & (train.label == "full_s2"))].groupby("layer").proj_done.mean()
            done = train[((train.suite == "l4") & (train.label == "full_s4"))
                         | ((train.suite == "l3") & (train.label == "full_s3"))].groupby("layer").proj_done.mean()
            gap = done - not_done
            test_l4 = proj[(proj.split == "test") & (proj.suite == "l4")]
            piv = test_l4.groupby(["layer", "label"]).proj_done.mean().unstack()
            scaled = piv.sub(not_done, axis=0).div(gap, axis=0)
            n_layers = len(gap)
            n_test = int(test_l4[(test_l4.layer == sel_layer) & (test_l4.label == "no_last")].shape[0])
            for setting, closed_lbl, open_lbl in LAYER_CONTRASTS:
                delta = scaled[closed_lbl] - scaled[open_lbl]
                for layer_idx, val in delta.items():
                    rows.append(dict(
                        model=key, panel="layer", setting=setting, n=n_test, layer=int(layer_idx),
                        depth=int(layer_idx) / (n_layers - 1), mean=float(val),
                        selected_layer=sel_layer, band_end=sel_layer + band - 1, n_layers=n_layers,
                    ))
        return pd.DataFrame(rows)

    for cache_name in ("fig_mechanism_appendix.csv", "fig_mechanism.csv"):
        cache_path = style.DATA_DIR / cache_name
        if cache_path.exists():
            cached = pd.read_csv(cache_path)
            if "panel" in cached.columns:
                sub = cached[cached["panel"] == "layer"].copy()
                if not sub.empty:
                    keep = ["model", "panel", "setting", "n", "layer", "depth", "mean",
                            "selected_layer", "band_end", "n_layers"]
                    return sub[keep].reset_index(drop=True)
    raise FileNotFoundError("All-layer projections.csv not readable and no cached layer table found.")


def readout_matrix_data() -> pd.DataFrame:
    rows = []
    for key in MECH:
        layer = int(selection(key)["selected_layer"])
        p_finish = parse_t1_p_finish(key)
        source = style.STAGE3 / "10_features" / key / "directions" / f"projections_layer{layer}.csv"
        proj = pd.read_csv(source, usecols=["suite", "split", "label", "layer", "proj_done"])
        proj = proj[proj.layer == layer]
        train = proj[proj.split == "train"]
        not_done = train[((train.suite == "l4") & (train.label == "full_s3"))
                         | ((train.suite == "l3") & (train.label == "full_s2"))].proj_done.mean()
        done = train[((train.suite == "l4") & (train.label == "full_s4"))
                     | ((train.suite == "l3") & (train.label == "full_s3"))].proj_done.mean()
        test = proj[proj.split == "test"]
        for suite, label, _ in READ_COLS:
            vals = (test[(test.suite == suite) & (test.label == label)].proj_done - not_done) / (done - not_done)
            rows.append(dict(
                model=key, panel="read_matrix", setting=f"{suite}:{label}", n=len(vals), layer=layer,
                mean=float(vals.mean()), p_finish_pct=100.0 * p_finish[(suite, label)],
            ))
    return pd.DataFrame(rows)


def add_data() -> pd.DataFrame:
    rows = []
    for key in MECH:
        t4 = summary(key)["t4"]
        rows.append(dict(model=key, panel="add", setting="none", dose=0.0,
                         value=100 * t4["structural_l4:no_third:none"]["false_finish"],
                         n=t4["structural_l4:no_third:none"]["n"]))
        for name in sorted(k for k in t4 if k.startswith("structural_l4:no_third:add:done:")):
            dose = float(name.rsplit(":", 1)[1])
            rows.append(dict(model=key, panel="add", setting=f"add d_done {dose:g}x", dose=dose,
                             value=100 * t4[name]["false_finish"], n=t4[name]["n"]))
    return pd.DataFrame(rows)


def clamp_data() -> pd.DataFrame:
    rows = []
    for key in MECH:
        s = summary(key)
        for part, name, text in CLAMP_ROWS:
            if part == "t23":
                entry = s["t23"]
                values = {
                    "none": entry[f"{name}:clamp:done:None"]["greedy_finish_base"],
                    "done": entry[f"{name}:clamp:done:None"]["greedy_finish_edited"],
                    "prog": entry[f"{name}:clamp:prog:None"]["greedy_finish_edited"],
                    "random": float(np.mean([entry[f"{name}:clamp:rand{r}:None"]["greedy_finish_edited"]
                                             for r in range(3)])),
                }
            else:
                entry = s["t4"]
                values = {
                    "none": entry[f"{name}:none"]["false_finish"],
                    "done": entry[f"{name}:clamp:done"]["false_finish"],
                    "prog": entry[f"{name}:clamp:prog"]["false_finish"],
                    "random": np.nan,
                }
            for setting, value in values.items():
                rows.append(dict(model=key, panel="clamp", setting=f"{text}: {setting}", value=100 * value))
    return pd.DataFrame(rows)


def draw_cell(ax, x, y, val, cmap, vmin, vmax, fmt_str, *, fontsize=6.0, border_lw=1.1):
    norm_v = np.clip((val - vmin) / max(vmax - vmin, 1e-9), 0.0, 1.0)
    rgba = cmap(norm_v)
    rect = plt.Rectangle((x - 0.5, y - 0.5), 1.0, 1.0, facecolor=rgba, edgecolor="white", lw=border_lw, zorder=2)
    ax.add_patch(rect)
    lum = 0.299 * rgba[0] + 0.587 * rgba[1] + 0.114 * rgba[2]
    txt_color = "white" if lum < 0.52 else style.INK
    ax.text(x, y, fmt_str, ha="center", va="center", fontsize=fontsize, color=txt_color, zorder=3)


def main() -> None:
    layers = layer_data()
    read_mat = readout_matrix_data()
    add = add_data()
    clamp = clamp_data()

    fig = plt.figure(figsize=(style.TEXT_WIDTH, 6.00))

    # Row 1: (a) binned depth heatmap + (b) continuous depth curve
    ax_a = fig.add_axes([0.138, 0.745, 0.422, 0.172])
    ax_b = fig.add_axes([0.635, 0.745, 0.352, 0.172])
    # Row 2: (c) dual-model controlled-step & semantic readout heatmap
    ax_c = fig.add_axes([0.138, 0.405, 0.849, 0.192])
    # Row 3: (d) score-commit coupling (27B L50) + (e) closed-loop add + (f) clamp vs controls
    ax_d = fig.add_axes([0.072, 0.074, 0.242, 0.212])
    ax_e = fig.add_axes([0.392, 0.074, 0.228, 0.212])
    ax_f = fig.add_axes([0.660, 0.074, 0.328, 0.212])

    # ---- (a) Space: 10-bin normalized-depth heatmap ----
    edges = np.linspace(0.0, 1.0, 11)
    row_specs = [
        ("qwen3.5-27b", "k3_closure", "27B  $k{=}3$", CMAP_27B),
        ("qwen3.5-27b", "k2_closure", "27B  $k{=}2$", CMAP_27B),
        ("qwen3-8b", "k3_closure", "8B   $k{=}3$", CMAP_8B),
        ("qwen3-8b", "k2_closure", "8B   $k{=}2$", CMAP_8B),
    ]
    bin_rows = []
    for r_idx, (mkey, setting, rlabel, cmap) in enumerate(row_specs):
        y = len(row_specs) - 1 - r_idx
        sub = layers[(layers.model == mkey) & (layers.setting == setting)]
        for b in range(10):
            lo, hi = edges[b], edges[b + 1]
            mask = (sub["depth"] >= lo) & (sub["depth"] <= hi if b == 9 else sub["depth"] < hi)
            val = float(sub.loc[mask, "mean"].mean())
            bin_rows.append(dict(model=mkey, panel="layer_bin", setting=f"{setting}:bin{b}", mean=val))
            txt = "0.00" if abs(val) < 0.005 else f"{val:.2f}"
            draw_cell(ax_a, b, y, val, cmap, 0.0, 0.60, txt, fontsize=5.6, border_lw=1.0)
    ax_a.axhline(1.5, color="white", lw=2.2, zorder=4)
    ax_a.set_xlim(-0.5, 9.5)
    ax_a.set_ylim(-0.5, 3.5)
    ax_a.set_xticks(range(10))
    ax_a.set_xticklabels([f".{b}" if b > 0 else "0" for b in range(10)])
    ax_a.set_yticks([3, 2, 1, 0])
    ax_a.set_yticklabels([r[2] for r in row_specs], fontsize=style.SMALL - 0.2)
    ax_a.tick_params(axis="both", length=0)
    for sp in ax_a.spines.values():
        sp.set_visible(False)
    ax_a.set_xlabel("Normalized depth bin $l/(L{-}1)$ (decile start)")
    style.panel_title(ax_a, "a", "Layer-wise closure shift $\\Delta s(\\mathbf{h})$ (binned)")

    # ---- (b) Space: continuous normalized-depth curves ----
    ax_b.axhline(0, color=style.AXIS, lw=0.6, ls=(0, (2, 2)), zorder=1)
    style.hgrid(ax_b)
    band_cfg = {
        "qwen3.5-27b": ("27B\nL50–55", 0.14),
        "qwen3-8b": ("8B\nL21–26", 0.11),
    }
    for mkey in MECH:
        color, marker = MODEL_COLORS[mkey], MODEL_MARKERS[mkey]
        sub_k3 = layers[(layers.model == mkey) & (layers.setting == "k3_closure")].sort_values("layer")
        sub_k2 = layers[(layers.model == mkey) & (layers.setting == "k2_closure")].sort_values("layer")
        n_l = int(sub_k3["n_layers"].iloc[0])
        sel_l = int(sub_k3["selected_layer"].iloc[0])
        end_l = int(sub_k3["band_end"].iloc[0])
        x0, x1 = sel_l / (n_l - 1), end_l / (n_l - 1)
        btext, balpha = band_cfg[mkey]
        ax_b.axvspan(x0, x1, color=color, alpha=balpha, lw=0, zorder=0)
        ax_b.text((x0 + x1) / 2, 0.735, btext, ha="center", va="top", fontsize=style.SMALL - 1.1,
                  linespacing=0.95, color=color)
        ax_b.plot(sub_k3["depth"], sub_k3["mean"], color=color, lw=style.LINE + 0.1, zorder=3)
        ax_b.plot(sub_k2["depth"], sub_k2["mean"], color=color, lw=style.LINE - 0.15, ls="--", alpha=0.85, zorder=2)
        sel_pt = sub_k3[sub_k3["layer"] == sel_l].iloc[0]
        ax_b.plot(sel_pt["depth"], sel_pt["mean"], marker=marker, color=color, ms=style.MARKER + 0.2, ls="none", zorder=4)
    ax_b.set_xlim(-0.02, 1.02)
    ax_b.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_b.set_xticklabels(["0.0", "0.25", "0.50", "0.75", "1.0"])
    ax_b.set_ylim(-0.06, 0.76)
    ax_b.set_yticks([0.0, 0.2, 0.4, 0.6])
    ax_b.set_xlabel("Normalized layer depth $l/(L{-}1)$")
    ax_b.set_ylabel("$\\Delta s(\\mathbf{h})$")
    line_handles = [
        Line2D([], [], color=style.INK, lw=style.LINE + 0.1, ls="-", label="$k{=}3$"),
        Line2D([], [], color=style.INK, lw=style.LINE - 0.15, ls="--", label="$k{=}2$"),
    ]
    ax_b.legend(handles=line_handles, loc="upper left", bbox_to_anchor=(0.0, 0.99),
                fontsize=style.SMALL - 0.5, handlelength=1.5, labelspacing=0.2)
    style.panel_title(ax_b, "b", "Continuous depth profile")

    # ---- (c) Time & Semantics: Dual-model controlled-step readout matrix ----
    mat_rows = [
        ("qwen3.5-27b", "s", "27B  $s(\\mathbf{h})$", CMAP_27B, 0.0, 1.0),
        ("qwen3.5-27b", "p", "27B  $P(\\mathrm{Fin})$ %", CMAP_27B, 0.0, 100.0),
        ("qwen3-8b", "s", "8B   $s(\\mathbf{h})$", CMAP_8B, 0.0, 1.0),
        ("qwen3-8b", "p", "8B   $P(\\mathrm{Fin})$ %", CMAP_8B, 0.0, 100.0),
    ]
    xs = [i if i < 10 else i + 0.35 for i in range(len(READ_COLS))]
    for r_idx, (mkey, metric, rlabel, cmap, vmin, vmax) in enumerate(mat_rows):
        y = len(mat_rows) - 1 - r_idx
        for c_idx, (suite, label, _) in enumerate(READ_COLS):
            row = read_mat[(read_mat.model == mkey) & (read_mat.setting == f"{suite}:{label}")].iloc[0]
            if metric == "s":
                val = float(row["mean"])
                txt = f"{val:.2f}" if abs(val) >= 0.005 else "0.00"
            else:
                val = float(row["p_finish_pct"])
                txt = f"{val:.0f}" if val >= 0.95 or val < 0.05 else f"{val:.1f}"
            draw_cell(ax_c, xs[c_idx], y, val, cmap, vmin, vmax, txt, fontsize=5.8, border_lw=1.0)
    ax_c.axhline(1.5, color="white", lw=2.4, zorder=4)
    for vx in (3.5, 5.5, 8.5):
        ax_c.axvline(vx, color=style.AXIS, lw=0.5, ls=":", zorder=5)
    ax_c.set_xlim(-0.5, xs[-1] + 0.5)
    ax_c.set_ylim(-0.5, 3.5)
    ax_c.set_xticks(xs)
    ax_c.set_xticklabels([c[2] for c in READ_COLS], fontsize=style.SMALL - 0.5, linespacing=0.95)
    ax_c.set_yticks([3, 2, 1, 0])
    ax_c.set_yticklabels([r[2] for r in mat_rows], fontsize=style.SMALL - 0.2)
    ax_c.tick_params(axis="both", length=0)
    for sp in ax_c.spines.values():
        sp.set_visible(False)
    ax_c.text(4.5, 3.62, "L4 Structural (controlled steps $k$, $n{=}120$)", ha="center", va="bottom",
              fontsize=style.SMALL - 0.3, color=style.MUTED)
    ax_c.text(11.35, 3.62, "Semantic ($n{=}110$)", ha="center", va="bottom",
              fontsize=style.SMALL - 0.3, color=style.MUTED)
    ax_c.set_title("(c) Controlled-step and semantic readout matrix (selected layer: 27B L50, 8B L21)",
                   loc="left", pad=16.5)

    # ---- (d) Score-commit coupling scatter (Qwen3.5-27B L50, moved from main text) ----
    c_rows = []
    rm27 = read_mat[read_mat.model == "qwen3.5-27b"].set_index("setting")
    for grp, lbl, step_k in COUPLING_TRACKS:
        rec = rm27.loc[f"l4:{lbl}"]
        c_rows.append(dict(group=grp, label=lbl, step_k=step_k, s_mean=float(rec["mean"]),
                           p_finish_pct=float(rec["p_finish_pct"])))
    cdf = pd.DataFrame(c_rows)
    unfin = cdf[cdf.label != "full_s4"]
    r_unfin = float(np.corrcoef(unfin["s_mean"], unfin["p_finish_pct"])[0, 1])
    slope, intercept = np.polyfit(unfin["s_mean"], unfin["p_finish_pct"], 1)

    style.hgrid(ax_d)
    ax_d.axvline(0.0, color=style.AXIS, lw=0.55, ls=(0, (2, 2)), zorder=1)
    x_fit = np.linspace(-0.08, 0.58, 50)
    ax_d.plot(x_fit, np.clip(slope * x_fit + intercept, -4, 105), color=style.MUTED, lw=0.8, ls=":", zorder=2)

    full_c = cdf[cdf.group == "full"]
    open_c = cdf[cdf.group == "open"]
    cls_c = cdf[cdf.group == "closed"].sort_values("step_k")
    exp_c = cdf[cdf.group == "explicit"].iloc[0]

    ax_d.plot(cls_c.s_mean, cls_c.p_finish_pct, color=C_CLOSED, lw=0.95, alpha=0.55, zorder=2)
    ax_d.plot(full_c.s_mean, full_c.p_finish_pct, color=C_FULL, marker="o", ms=style.MARKER + 0.1, ls="none", zorder=3)
    ax_d.plot(open_c.s_mean + 0.025, open_c.p_finish_pct, color=C_OPEN, marker="s", ms=style.MARKER - 0.1,
              ls="none", zorder=3)
    ax_d.plot(cls_c.s_mean, cls_c.p_finish_pct, color=C_CLOSED, marker="^", ms=style.MARKER + 0.4, ls="none", zorder=4)
    ax_d.plot([exp_c.s_mean], [exp_c.p_finish_pct], color=C_EXPL, marker="D", ms=style.MARKER + 0.2,
              mfc="white", mec=C_EXPL, mew=1.0, ls="none", zorder=5)

    ax_d.annotate(
        "Full $s_1$–$s_3$\n& Open", xy=(0.0, 2.5), xytext=(0.08, 37.0),
        ha="center", va="bottom", fontsize=style.SMALL - 0.8, color=style.MUTED, linespacing=0.92,
        bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.88),
        arrowprops=dict(arrowstyle="-|>", color=style.MUTED, lw=0.6, shrinkA=1, shrinkB=2),
        zorder=6,
    )
    cls_offsets = {1: (5, -1), 2: (-6, 4), 3: (5, 0)}
    cls_ha = {1: "left", 2: "right", 3: "left"}
    for _, row in cls_c.iterrows():
        k = int(row.step_k)
        ax_d.annotate(f"$k{{=}}{k}$", (row.s_mean, row.p_finish_pct), xytext=cls_offsets[k],
                      textcoords="offset points", ha=cls_ha[k], va="center",
                      fontsize=style.SMALL - 0.7, color=C_CLOSED, fontweight="bold")
    ax_d.annotate("Expl.", (exp_c.s_mean, exp_c.p_finish_pct), xytext=(5, -1), textcoords="offset points",
                  ha="left", va="center", fontsize=style.SMALL - 0.8, color=C_EXPL)
    f4 = full_c[full_c.step_k == 4].iloc[0]
    ax_d.annotate("Full $s_4$", (f4.s_mean, f4.p_finish_pct), xytext=(-5, -3), textcoords="offset points",
                  ha="right", va="top", fontsize=style.SMALL - 0.7, color=C_FULL, fontweight="bold")
    ax_d.text(0.04, 0.94, f"$r = {r_unfin:.3f}$\n(unfinished)", transform=ax_d.transAxes,
              ha="left", va="top", fontsize=style.SMALL - 0.6, color=style.INK, linespacing=0.98,
              bbox=dict(boxstyle="round,pad=0.18", facecolor=style.SHADE, edgecolor="none"))
    ax_d.set_xlim(-0.18, 1.10)
    ax_d.set_xticks([0.0, 0.5, 1.0])
    ax_d.set_ylim(-8, 113)
    ax_d.set_yticks([0, 25, 50, 75, 100])
    ax_d.set_xlabel("Completion score $s(\\mathbf{h})$")
    ax_d.set_ylabel("$P(\\mathrm{Finish})$ (%)")
    style.panel_title(ax_d, "d", "Score–commit (27B)")

    # ---- (e) Closed-loop Add on L4 No third ----
    for mkey in MECH:
        color, marker = MODEL_COLORS[mkey], MODEL_MARKERS[mkey]
        rows_m = add[add.model == mkey].sort_values("dose")
        ax_e.plot(rows_m.dose, rows_m.value, color=color, marker=marker, lw=style.LINE + 0.1, zorder=3)
        for x, v in zip(rows_m.dose, rows_m.value):
            if v > 20:
                ax_e.annotate(f"{v:.1f}", (x, v), xytext=(-3, 3), textcoords="offset points", ha="right",
                              va="bottom", fontsize=style.SMALL - 0.5, color=color, fontweight="bold")
    style.hgrid(ax_e)
    ax_e.set_xticks([0, 1, 2, 4])
    ax_e.set_xticklabels(["0", "1$\\times$", "2$\\times$", "4$\\times$"])
    ax_e.set_xlim(-0.35, 4.4)
    ax_e.set_ylim(-4, 83)
    ax_e.set_yticks([0, 20, 40, 60, 80])
    ax_e.set_xlabel("Added $\\mathbf{d}_{\\mathrm{done}}$ ($\\alpha$)")
    ax_e.set_ylabel("First false finish (%)")
    style.panel_title(ax_e, "e", "Closed-loop add")

    # ---- (f) Clamp vs. controls ----
    group_top = []
    for pos, (_, _, text) in enumerate(CLAMP_ROWS):
        y = len(CLAMP_ROWS) - 1 - pos
        group_top.append((y, text))
        if "Full chain" in text:
            ax_f.axhspan(y - 0.48, y + 0.38, color=style.SHADE, lw=0, zorder=0)
        for mkey in MECH:
            color, marker = MODEL_COLORS[mkey], MODEL_MARKERS[mkey]
            get = lambda s: clamp[(clamp.model == mkey) & (clamp.setting == f"{text}: {s}")].value.iloc[0]
            yy = y + (0.02 if mkey == MECH[0] else -0.28)
            base, done, prog, rand = get("none"), get("done"), get("prog"), get("random")
            ax_f.plot([base, done], [yy, yy], color=style.NEUTRAL, lw=1.6, zorder=1, solid_capstyle="butt")
            ax_f.plot(base, yy, marker="o", ms=style.MARKER, mfc="white", mec=color, mew=0.9,
                      ls="none", zorder=3)
            ax_f.plot(done, yy, marker=marker, ms=style.MARKER + 0.3, color=color, ls="none", zorder=4)
            ax_f.plot(prog, yy + 0.09, marker="x", ms=style.MARKER - 0.9, mew=0.75, color=style.MUTED, ls="none",
                      zorder=2)
            if not np.isnan(rand):
                ax_f.plot(rand, yy - 0.09, marker="+", ms=style.MARKER - 0.5, mew=0.75, color=style.MUTED,
                          ls="none", zorder=2)
    for y, text in group_top:
        ax_f.text(32, y + 0.24, text, ha="left", va="center", fontsize=style.SMALL - 0.3, color=style.INK)
    ax_f.set_yticks([])
    ax_f.spines["left"].set_visible(False)
    ax_f.set_ylim(-0.52, len(CLAMP_ROWS) - 0.52)
    ax_f.set_xlim(30, 104)
    ax_f.set_xticks([40, 60, 80, 100])
    ax_f.grid(axis="x", color=style.GRID, lw=0.5)
    ax_f.set_xlabel("Finish / false finish (%)")
    style.panel_title(ax_f, "f", "Clamp vs. controls")

    # ---- Top shared legend ----
    handles = [
        Line2D([], [], color=MODEL_COLORS["qwen3.5-27b"], marker=MODEL_MARKERS["qwen3.5-27b"],
               lw=style.LINE + 0.1, ms=style.MARKER + 0.4, label="Qwen3.5-27B"),
        Line2D([], [], color=MODEL_COLORS["qwen3-8b"], marker=MODEL_MARKERS["qwen3-8b"],
               lw=style.LINE + 0.1, ms=style.MARKER + 0.4, label="Qwen3-8B"),
        Line2D([], [], ls="none", marker="o", ms=style.MARKER, mfc="white", mec=style.MUTED, label="no edit"),
        Line2D([], [], ls="none", marker="x", ms=style.MARKER - 0.6, mew=0.8, color=style.MUTED,
               label="$\\mathbf{d}_{\\mathrm{prog}}$ control"),
        Line2D([], [], ls="none", marker="+", ms=style.MARKER - 0.2, mew=0.8, color=style.MUTED,
               label="random control"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.51, 0.992), ncol=5, columnspacing=1.2)

    cdf_out = cdf.assign(model="qwen3.5-27b", panel="coupling", setting=cdf["label"],
                         mean=cdf["s_mean"], r_unfinished=r_unfin)
    out = pd.concat([layers, pd.DataFrame(bin_rows), read_mat, cdf_out, add, clamp], ignore_index=True)
    style.save(fig, "fig_mechanism_appendix", out)
    print(f"wrote figures/fig_mechanism_appendix.pdf and figures/data/fig_mechanism_appendix.csv (r_unfin={r_unfin:.4f})")


if __name__ == "__main__":
    main()
