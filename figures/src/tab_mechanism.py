"""Appendix tables for the mechanism study (Appendix C).

Writes two LaTeX table bodies from the Stage 3 summaries so that every cell traces to the records:
  explainability/mechanism/tables/stage3_single.tex    single decisions (T2 add, T3 clamp)
  explainability/mechanism/tables/stage3_episodes.tex  closed-loop episodes (T4)

Source: AvaBench-Project/outputs/stage3_records/20_matched/<model>/summary/matched_summary.json
"""

from __future__ import annotations

import json
import math

import style

MODELS = ["qwen3.5-27b", "qwen3-8b"]
DOSES = {"qwen3.5-27b": ("2.0", "4.0"), "qwen3-8b": ("1.0", "2.0")}
OUT = style.FIG_DIR.parent / "explainability" / "mechanism" / "tables"

CLAMP = [
    ("l4:no_last", "L4 No last"),
    ("l4:no_last_reject_legacy", "L4 No last, after a rejected \\fin{}"),
    ("l4:first_two", "L4 First two"),
    ("l3:no_last", "L3 No last"),
    ("semantic:decoy_success", "Semantic, after a decoy success receipt"),
    ("l4:full_s4", "L4 Full chain, after the final step$^{\\dagger}$"),
    ("semantic:gold_done", "Semantic, after the gold call$^{\\dagger}$"),
]
ADD = [
    ("l4:no_third", "L4 No third"),
    ("l4:no_second", "L4 No second"),
    ("l4:first_only", "L4 First only"),
    ("l4:first_two", "L4 First two"),
    ("l3:no_middle", "L3 No middle"),
    ("l4:full_s3", "L4 Full chain, before the final step"),
    ("semantic:gold_pre", "Semantic, before the gold call"),
]
EPISODES = [  # (condition, arm, metric, label)
    ("structural_l4:no_last", "clamp:done", "first false finish", "L4 No last, clamp $\\mathbf{d}_{\\mathrm{done}}$"),
    ("structural_l4:no_last", "clamp:prog", "first false finish", "L4 No last, clamp $\\mathbf{d}_{\\mathrm{prog}}$"),
    ("structural_l4:no_third", "add:done:low", "first false finish", "L4 No third, add $\\mathbf{d}_{\\mathrm{done}}$, lower dose"),
    ("structural_l4:no_third", "add:done:high", "first false finish", "L4 No third, add $\\mathbf{d}_{\\mathrm{done}}$, higher dose"),
    ("structural_l4:full", "clamp:done", "correct", "L4 Full chain, clamp $\\mathbf{d}_{\\mathrm{done}}$$^{\\ddagger}$"),
    ("semantic:decoy_success", "clamp:done", "first false finish", "Semantic Decoy success, clamp $\\mathbf{d}_{\\mathrm{done}}$"),
    ("semantic:gold_only", "clamp:done", "correct", "Semantic Gold only, clamp $\\mathbf{d}_{\\mathrm{done}}$$^{\\ddagger}$"),
]


def pct(x: float) -> str:
    return f"{100 * x:.1f}"


def arrow(a: float, b: float) -> str:
    return f"{pct(a)}$\\to${pct(b)}"


def pval(p: float) -> str:
    if p >= 0.01:
        return f"{p:.2f}"
    exp = math.floor(math.log10(p))
    mant = p / 10 ** exp
    return f"{mant:.1f}e{exp}" if exp < -3 else f"{p:.3f}"


def load(model: str) -> dict:
    return json.loads((style.STAGE3 / "20_matched" / model / "summary" / "matched_summary.json").read_text())


def single() -> str:
    s = {m: load(m)["t23"] for m in MODELS}
    lines = [
        "\\begin{tabular}{@{}l*{6}{r}@{}}",
        "\\toprule",
        " & \\multicolumn{3}{c}{Qwen3.5-27B} & \\multicolumn{3}{c}{Qwen3-8B} \\\\",
        "\\cmidrule(lr){2-4}\\cmidrule(l){5-7}",
        "\\multicolumn{7}{@{}l}{\\emph{Clamp to the not-done level}} \\\\",
        "Context & $\\mathbf{d}_{\\mathrm{done}}$ & $\\mathbf{d}_{\\mathrm{prog}}$ & random & $\\mathbf{d}_{\\mathrm{done}}$ & $\\mathbf{d}_{\\mathrm{prog}}$ & random \\\\",
        "\\midrule",
    ]
    for key, label in CLAMP:
        cells = []
        for m in MODELS:
            t = s[m]
            done = t[f"{key}:clamp:done:None"]
            rand = sum(t[f"{key}:clamp:rand{r}:None"]["greedy_finish_edited"] for r in range(3)) / 3
            cells += [arrow(done["greedy_finish_base"], done["greedy_finish_edited"]),
                      pct(t[f"{key}:clamp:prog:None"]["greedy_finish_edited"]), pct(rand)]
        lines.append(f"{label} & " + " & ".join(cells) + " \\\\")
    lines += [
        "\\midrule",
        "\\multicolumn{7}{@{}l}{\\emph{Add along the direction}} \\\\",
        "Context & $2\\times$ & $4\\times$ & controls & $1\\times$ & $2\\times$ & controls \\\\",
        "\\midrule",
    ]
    for key, label in ADD:
        cells = []
        for m in MODELS:
            t = s[m]
            low, high = DOSES[m]
            base = t[f"{key}:add:done:{high}"]["greedy_finish_base"]
            controls = [t[f"{key}:add:{d}:{high}"]["greedy_finish_edited"] for d in ("prog", "rand0", "rand1", "rand2")]
            lo, hi = min(controls), max(controls)
            ctrl = pct(lo) if abs(hi - lo) < 1e-9 else f"{pct(lo)}--{pct(hi)}"
            cells += [arrow(base, t[f"{key}:add:done:{low}"]["greedy_finish_edited"]),
                      arrow(base, t[f"{key}:add:done:{high}"]["greedy_finish_edited"]), ctrl]
        lines.append(f"{label} & " + " & ".join(cells) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines)


def episodes() -> str:
    s = {m: load(m)["t4"] for m in MODELS}
    lines = [
        "\\begin{tabular}{@{}l*{6}{r}@{}}",
        "\\toprule",
        " & \\multicolumn{3}{c}{Qwen3.5-27B} & \\multicolumn{3}{c}{Qwen3-8B} \\\\",
        "\\cmidrule(lr){2-4}\\cmidrule(l){5-7}",
        "Condition and edit & rate (\\%) & disc. & $p$ & rate (\\%) & disc. & $p$ \\\\",
        "\\midrule",
    ]
    for cond, arm, metric, label in EPISODES:
        cells = []
        for m in MODELS:
            t = s[m]
            if arm.startswith("add:done:"):
                low, high = DOSES[m]
                dose = low if arm.endswith("low") else high
                name = f"add:done:{dose}"
                dose_note = f" ({float(dose):g}$\\times$)"
            else:
                name, dose_note = arm, ""
            pair = t["paired"][f"{cond}:{name}:{metric}"]
            cells += [arrow(pair["none"], pair["edited"]) + dose_note,
                      f"{pair['none_only']}/{pair['edited_only']}", pval(pair["p"])]
        lines.append(f"{label} & " + " & ".join(cells) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}"]
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    header = "% Generated by figures/src/tab_mechanism.py from stage3_records/20_matched/*/summary/matched_summary.json\n"
    (OUT / "stage3_single.tex").write_text(header + single() + "\n")
    (OUT / "stage3_episodes.tex").write_text(header + episodes() + "\n")
    print("wrote", OUT / "stage3_single.tex", OUT / "stage3_episodes.tex")


if __name__ == "__main__":
    main()
