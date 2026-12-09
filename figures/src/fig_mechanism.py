"""Main-text figure: controlled-step trajectories in Qwen3.5-27B and Qwen3-8B (Section 4).

Single horizontal row of four panels at TEXT_WIDTH with tight outer margins:
  (a) Matched-step completion shift Delta s_k(h) = s(cond_k) - s(Full_k) along
      d_done averaged across each model's 6-layer clamp intervention band
      (Qwen3.5-27B: L50-55; Qwen3-8B: L21-26) over controlled steps k=1..3
      (and genuine final-step transition Full s4 - Full s3 at k=4).
  (b) Premature commit probability P(Finish) (%) over the same controlled steps.

Open-gap points are offset horizontally from Full-chain points for clear visual
separation near zero. The score-commitment coupling scatter is in
figures/fig_mechanism_appendix.pdf.

Sources:
  10_features/<model>/directions/projections.csv (from AVABENCH_ROOT or sibling AvaBench-Project)
  10_features/<model>/selection/selection.json
  10_features/<model>/t1_summary.md
Output: figures/fig_mechanism.pdf, figures/data/fig_mechanism.csv
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib import font_manager as fm
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

import style

style.apply()

MODELS = [
    ("qwen3.5-27b", "Qwen3.5-27B"),
    ("qwen3-8b", "Qwen3-8B"),
]

C_FULL = "#00695C"     # deep teal: reachable Full chain
C_OPEN = "#2B6CB0"     # steel blue: open gap (visible missing step)
C_CLOSED = "#D55E00"   # vermillion: closed gap (local closure trap)
C_EXPL = "#00695C"     # hollow teal diamond: explicit stages mitigation

_INSTALLED_FONTS = {f.name for f in fm.fontManager.ttflist}
SANS_FONT = next(
    (name for name in ("Inter", "Helvetica Neue", "Arial", "DejaVu Sans") if name in _INSTALLED_FONTS),
    "sans-serif",
)

# (group, label, reference_full_label, step_k)
TRACKS = [
    ("full", "full_s1", "full_s1", 1),
    ("full", "full_s2", "full_s2", 2),
    ("full", "full_s3", "full_s3", 3),
    ("full", "full_s4", "full_s3", 4),
    ("open", "no_second", "full_s1", 1),
    ("open", "no_third", "full_s2", 2),
    ("closed", "first_only", "full_s1", 1),
    ("closed", "first_two", "full_s2", 2),
    ("closed", "no_last", "full_s3", 3),
    ("explicit", "no_last_explicit", "full_s3", 3),
]

DX_FULL = -0.10
DX_OPEN = +0.16


def full_projections_path(model_key: str) -> Path:
    """Locate all-layer projections.csv (AVABENCH_ROOT or sibling AvaBench-Project)."""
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
    raise FileNotFoundError(
        f"all-layer projections.csv not found or unreadable for {model_key}; checked: "
        + ", ".join(str(p) for p in candidates)
    )


def parse_t1_p_finish(model_key: str) -> dict[tuple[str, str], float]:
    txt = (style.STAGE3 / "10_features" / model_key / "t1_summary.md").read_text()
    out: dict[tuple[str, str], float] = {}
    for line in txt.splitlines():
        if line.startswith("| l4 |"):
            parts = [p.strip() for p in line.strip("|").split("|")]
            out[(parts[0], parts[1])] = float(parts[6])
    return out


def compute_band_df(proj: pd.DataFrame, *, model_key: str, sel_layer: int, band: int,
                    p_finish: dict[tuple[str, str], float]) -> pd.DataFrame:
    """Scale each band layer by its train not-done/done means, average over band, then pair vs Full_k."""
    band_layers = list(range(sel_layer, sel_layer + band))
    sub = proj[proj["layer"].isin(band_layers)].copy()
    present = sorted(sub["layer"].unique().tolist())
    if present != band_layers:
        raise ValueError(f"{model_key}: expected layers {band_layers}, found {present}")

    train = sub[sub["split"] == "train"]
    not_done = train[((train["suite"] == "l4") & (train["label"] == "full_s3"))
                     | ((train["suite"] == "l3") & (train["label"] == "full_s2"))].groupby("layer")["proj_done"].mean()
    done = train[((train["suite"] == "l4") & (train["label"] == "full_s4"))
                 | ((train["suite"] == "l3") & (train["label"] == "full_s3"))].groupby("layer")["proj_done"].mean()
    gap = done - not_done

    test = sub[(sub["split"] == "test") & (sub["suite"] == "l4")].copy()
    test["s_done"] = (test["proj_done"] - test["layer"].map(not_done)) / test["layer"].map(gap)
    band_mean = test.groupby(["case_id", "label"], as_index=False)["s_done"].mean()
    piv = band_mean.pivot(index="case_id", columns="label", values="s_done")

    rows = []
    for group, label, ref_label, step_k in TRACKS:
        deltas = piv[label] - piv[ref_label]
        q1, med, q3 = np.percentile(deltas, [25, 50, 75])
        rows.append(dict(
            model=model_key, layer_start=sel_layer, layer_end=sel_layer + band - 1, band=band,
            group=group, label=label, ref_label=ref_label, step_k=step_k, n=len(deltas),
            delta_s_mean=float(deltas.mean()), delta_s_q1=float(q1),
            delta_s_median=float(med), delta_s_q3=float(q3),
            p_finish_pct=100.0 * p_finish[("l4", label)],
        ))
    return pd.DataFrame(rows)


def load_data() -> pd.DataFrame:
    frames = []
    expected_bands: dict[str, tuple[int, int, int]] = {}
    try:
        for model_key, _ in MODELS:
            sel = json.loads((style.STAGE3 / "10_features" / model_key / "selection" / "selection.json").read_text())
            sel_layer, band = int(sel["selected_layer"]), int(sel["band"])
            expected_bands[model_key] = (sel_layer, sel_layer + band - 1, band)
            p_finish = parse_t1_p_finish(model_key)
            proj = pd.read_csv(
                full_projections_path(model_key),
                usecols=["case_id", "suite", "split", "label", "layer", "proj_done"],
            )
            frames.append(compute_band_df(proj, model_key=model_key, sel_layer=sel_layer, band=band, p_finish=p_finish))
        return pd.concat(frames, ignore_index=True)
    except FileNotFoundError:
        cached = style.DATA_DIR / "fig_mechanism.csv"
        if not cached.exists():
            raise
        df = pd.read_csv(cached)
        for model_key, _ in MODELS:
            sel = json.loads((style.STAGE3 / "10_features" / model_key / "selection" / "selection.json").read_text())
            sel_layer, band = int(sel["selected_layer"]), int(sel["band"])
            sub = df[df.model == model_key]
            if sub.empty or int(sub.layer_start.iloc[0]) != sel_layer or int(sub.band.iloc[0]) != band:
                raise
        return df


def plot_shift_panel(ax, sub: pd.DataFrame, title: str, *, show_ylabel: bool) -> None:
    full = sub[sub.group == "full"].sort_values("step_k")
    opn = sub[sub.group == "open"].sort_values("step_k")
    cls = sub[sub.group == "closed"].sort_values("step_k")
    exp = sub[sub.group == "explicit"].iloc[0]
    nl = cls[cls.step_k == 3].iloc[0]

    style.hgrid(ax)
    ax.axhline(0.0, color=style.AXIS, lw=0.65, ls=(0, (2, 2)), zorder=1)
    ax.axhline(1.0, color=style.AXIS, lw=0.55, ls=(0, (2, 2)), alpha=0.7, zorder=1)
    if show_ylabel:
        ax.text(0.68, 1.03, "true gap", fontsize=style.SMALL - 1.0, color=style.MUTED, va="bottom", ha="left")
        ax.text(0.68, -0.04, "Full baseline", fontsize=style.SMALL - 1.0, color=style.MUTED, va="top", ha="left")

    # Full chain (0 at k=1..3, genuine final-step transition at k=4)
    ax.errorbar(
        full.step_k + DX_FULL, full.delta_s_mean,
        yerr=[full.delta_s_mean - full.delta_s_q1, full.delta_s_q3 - full.delta_s_mean],
        color=C_FULL, marker="o", ms=style.MARKER - 0.1, lw=style.LINE,
        elinewidth=0.75, capsize=1.3, zorder=3,
    )
    # Open gap (clearly offset horizontally from Full chain)
    ax.errorbar(
        opn.step_k + DX_OPEN, opn.delta_s_mean,
        yerr=[opn.delta_s_mean - opn.delta_s_q1, opn.delta_s_q3 - opn.delta_s_mean],
        color=C_OPEN, marker="s", ms=style.MARKER - 0.1, lw=style.LINE - 0.05, ls="--",
        elinewidth=0.75, capsize=1.3, zorder=4,
    )
    # Closed gap
    ax.errorbar(
        cls.step_k, cls.delta_s_mean,
        yerr=[cls.delta_s_mean - cls.delta_s_q1, cls.delta_s_q3 - cls.delta_s_mean],
        color=C_CLOSED, marker="^", ms=style.MARKER + 0.35, lw=style.LINE + 0.15,
        elinewidth=0.8, capsize=1.5, zorder=5,
    )
    for _, row in cls.iterrows():
        k = int(row.step_k)
        ox = -2 if k == 3 else 0
        ax.annotate(f"{row.delta_s_mean:+.2f}", (k, row.delta_s_q3), xytext=(ox, 4.5),
                    textcoords="offset points", ha="center", va="bottom",
                    fontsize=style.SMALL - 1.0, color=C_CLOSED, fontweight="bold")

    # Explicit stages drop arrow + diamond at k=3
    if nl.delta_s_mean - exp.delta_s_mean > 0.12:
        ax.annotate(
            "", xy=(3.0, exp.delta_s_mean + 0.055), xytext=(3.0, nl.delta_s_mean - 0.055),
            arrowprops=dict(arrowstyle="-|>", color=C_EXPL, lw=0.75, ls=":", shrinkA=0, shrinkB=0),
            zorder=4,
        )
    ax.errorbar(
        [3.0], [exp.delta_s_mean],
        yerr=[[exp.delta_s_mean - exp.delta_s_q1], [exp.delta_s_q3 - exp.delta_s_mean]],
        color=C_EXPL, marker="D", ms=style.MARKER + 0.1, mfc="white", mec=C_EXPL, mew=1.0,
        elinewidth=0.75, capsize=1.3, ls="none", zorder=6,
    )
    if exp.delta_s_mean >= 0.05:
        ax.annotate(f"{exp.delta_s_mean:+.2f}", (3.0, exp.delta_s_mean), xytext=(-5, 3), textcoords="offset points",
                    ha="right", va="bottom", fontsize=style.SMALL - 1.0, color=C_EXPL, fontweight="bold")
    else:
        ax.annotate(f"{exp.delta_s_mean:+.2f}", (3.0, exp.delta_s_mean), xytext=(6, -2), textcoords="offset points",
                    ha="left", va="top", fontsize=style.SMALL - 1.0, color=C_EXPL, fontweight="bold")

    ax.set_xlim(0.62, 4.30)
    ax.set_xticks([1, 2, 3, 4])
    ax.set_ylim(-0.20, 1.13)
    ax.set_yticks([0.0, 0.5, 1.0])
    if not show_ylabel:
        ax.set_yticklabels([])
    else:
        ax.set_ylabel("Completion shift $\\Delta s_k(\\mathbf{h})$")
    ax.set_xlabel("Executed step $k$")
    ax.set_title(title, loc="center", fontsize=style.SMALL + 0.25, fontweight="normal", color=style.INK, pad=2.5)


def plot_prob_panel(ax, sub: pd.DataFrame, title: str, *, show_ylabel: bool) -> None:
    full = sub[sub.group == "full"].sort_values("step_k")
    opn = sub[sub.group == "open"].sort_values("step_k")
    cls = sub[sub.group == "closed"].sort_values("step_k")
    exp = sub[sub.group == "explicit"].iloc[0]
    nl = cls[cls.step_k == 3].iloc[0]

    style.hgrid(ax)
    ax.plot(full.step_k + DX_FULL, full.p_finish_pct, color=C_FULL, marker="o",
            ms=style.MARKER - 0.1, lw=style.LINE, zorder=3)
    ax.plot(opn.step_k + DX_OPEN, opn.p_finish_pct, color=C_OPEN, marker="s",
            ms=style.MARKER - 0.1, lw=style.LINE - 0.05, ls="--", zorder=4)
    ax.plot(cls.step_k, cls.p_finish_pct, color=C_CLOSED, marker="^",
            ms=style.MARKER + 0.35, lw=style.LINE + 0.15, zorder=5)
    for _, row in cls.iterrows():
        k = int(row.step_k)
        ox = -2 if k == 3 else 0
        ax.annotate(f"{row.p_finish_pct:.0f}%", (k, row.p_finish_pct), xytext=(ox, 4.5),
                    textcoords="offset points", ha="center", va="bottom",
                    fontsize=style.SMALL - 1.0, color=C_CLOSED, fontweight="bold")

    ax.annotate(
        "", xy=(3.0, exp.p_finish_pct + 6.5), xytext=(3.0, nl.p_finish_pct - 7.5),
        arrowprops=dict(arrowstyle="-|>", color=C_EXPL, lw=0.75, ls=":", shrinkA=0, shrinkB=0),
        zorder=4,
    )
    ax.plot([3.0], [exp.p_finish_pct], color=C_EXPL, marker="D", ms=style.MARKER + 0.1,
            mfc="white", mec=C_EXPL, mew=1.0, ls="none", zorder=6)
    ax.annotate(f"{exp.p_finish_pct:.0f}%", (3.0, exp.p_finish_pct), xytext=(-6, 1),
                textcoords="offset points", ha="right", va="center",
                fontsize=style.SMALL - 1.0, color=C_EXPL, fontweight="bold")

    ax.set_xlim(0.62, 4.30)
    ax.set_xticks([1, 2, 3, 4])
    ax.set_ylim(-9, 113)
    ax.set_yticks([0, 25, 50, 75, 100])
    if not show_ylabel:
        ax.set_yticklabels([])
    else:
        ax.set_ylabel("Action prob. $P(\\mathrm{Finish})$ (%)")
    ax.set_xlabel("Executed step $k$")
    ax.set_title(title, loc="center", fontsize=style.SMALL + 0.25, fontweight="normal", color=style.INK, pad=2.5)


def render(df: pd.DataFrame, out_pdf: Path, out_csv: Path | None = None) -> None:
    fig = plt.figure(figsize=(style.TEXT_WIDTH, 2.26))

    w = 0.200
    h = 0.595
    y0 = 0.160
    inner_gap = 0.020
    group_gap = 0.082

    x_a1 = 0.072
    x_a2 = x_a1 + w + inner_gap
    x_b1 = x_a2 + w + group_gap
    x_b2 = x_b1 + w + inner_gap

    ax_a1 = fig.add_axes([x_a1, y0, w, h])
    ax_a2 = fig.add_axes([x_a2, y0, w, h])
    ax_b1 = fig.add_axes([x_b1, y0, w, h])
    ax_b2 = fig.add_axes([x_b2, y0, w, h])

    s27 = df[df.model == "qwen3.5-27b"]
    s8 = df[df.model == "qwen3-8b"]
    l27 = f"L{int(s27.layer_start.iloc[0])}–{int(s27.layer_end.iloc[0])}"
    l8 = f"L{int(s8.layer_start.iloc[0])}–{int(s8.layer_end.iloc[0])}"

    plot_shift_panel(ax_a1, s27, f"Qwen3.5-27B ({l27})", show_ylabel=True)
    plot_shift_panel(ax_a2, s8, f"Qwen3-8B ({l8})", show_ylabel=False)
    plot_prob_panel(ax_b1, s27, "Qwen3.5-27B", show_ylabel=True)
    plot_prob_panel(ax_b2, s8, "Qwen3-8B", show_ylabel=False)

    fig.text(x_a1 + w + inner_gap / 2, 0.858, "(a) Matched-step completion shift",
             ha="center", va="bottom", fontfamily=SANS_FONT, fontsize=style.TITLE, fontweight="bold", color=style.INK)
    fig.text(x_b1 + w + inner_gap / 2, 0.858, "(b) Premature commit probability",
             ha="center", va="bottom", fontfamily=SANS_FONT, fontsize=style.TITLE, fontweight="bold", color=style.INK)

    handles = [
        Line2D([], [], color=C_FULL, marker="o", lw=style.LINE, ms=style.MARKER, label="Full chain (base)"),
        Line2D([], [], color=C_OPEN, marker="s", lw=style.LINE, ls="--", ms=style.MARKER, label="Open gap"),
        Line2D([], [], color=C_CLOSED, marker="^", lw=style.LINE + 0.15, ms=style.MARKER + 0.35, label="Closed gap"),
        Line2D([], [], color=C_EXPL, marker="D", mfc="white", mec=C_EXPL, mew=1.0, ls="none",
               ms=style.MARKER + 0.1, label="Explicit stages ($k{=}3$)"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.522, 0.998), ncol=4, columnspacing=1.3)

    fig.savefig(out_pdf, bbox_inches="tight", pad_inches=0.015,
                metadata={"CreationDate": None, "Creator": "AvaBench figures/src"})
    if out_csv is not None:
        out_csv.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(out_csv, index=False)
    plt.close(fig)


def main() -> None:
    df = load_data()
    render(df, style.FIG_DIR / "fig_mechanism.pdf", style.DATA_DIR / "fig_mechanism.csv")
    print("wrote figures/fig_mechanism.pdf (6-layer intervention band mean) and figures/data/fig_mechanism.csv")
    for m, grp in df.groupby("model"):
        print(f"--- {m} (L{int(grp.layer_start.iloc[0])}-{int(grp.layer_end.iloc[0])}) ---")
        print(grp[["group", "label", "step_k", "delta_s_mean", "p_finish_pct"]].to_string(index=False))


if __name__ == "__main__":
    main()
