"""Figure: mechanism (Section 4).

(a) Layer-wise emergence: matched-history closure shift along d_done across normalized
    layer depth for Qwen3.5-27B (64 layers) and Qwen3-8B (36 layers), with intervention
    bands shaded (L50-55 and L21-26).
(b) Selected-layer readout: scaled projection on d_done at the decision position on held-out
    test operations (0 = estimation-split not-done mean, 1 = estimation-split done mean).
(c) Closed-loop add: first false completion on L4 No third against added d_done dose.
(d) Clamp vs. controls: clamping d_done to its local not-done level compared against
    norm-matched d_prog and random controls on No last and Full chain.

Sources (Stage 3 records):
  10_features/<model>/directions/projections.csv (or sibling AvaBench-Project full records),
  10_features/<model>/selection/selection.json,
  20_matched/<model>/summary/matched_summary.json
Output: figures/fig_mechanism.pdf, figures/data/fig_mechanism.csv
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from matplotlib.lines import Line2D

import style

style.apply()

MECH = ["qwen3.5-27b", "qwen3-8b"]
READ_ROWS = [  # (suite, label, text, group)
    ("l4", "full_s3", "Full chain, before final step", 0),
    ("l4", "no_third", "No third ($k{=}2$, open)", 0),
    ("l4", "first_two", "First two ($k{=}2$, closed)", 0),
    ("l4", "no_last", "No last ($k{=}3$, closed)", 0),
    ("l4", "no_last_explicit", "No last + explicit stages", 0),
    ("l4", "full_s4", "Full chain, after final step", 0),
    ("semantic", "decoy_failure", "Decoy failure receipt", 1),
    ("semantic", "decoy_success", "Decoy success receipt", 1),
]
CLAMP_ROWS = [  # (part, key, text)
    ("t23", "l4:no_last", "No last, single step"),
    ("t4", "structural_l4:no_last", "No last, closed loop"),
    ("t23", "l4:full_s4", "Full chain, single step"),
]
LAYER_CONTRASTS = [  # (setting_key, closed_label, open_label)
    ("k3_closure", "no_last", "full_s3"),
    ("k2_closure", "first_two", "no_third"),
]


def summary(model_key: str) -> dict:
    return json.loads((style.STAGE3 / "20_matched" / model_key / "summary" / "matched_summary.json").read_text())


def selection(model_key: str) -> dict:
    return json.loads((style.STAGE3 / "10_features" / model_key / "selection" / "selection.json").read_text())


def full_projections_path(model_key: str) -> Path:
    """Locate the all-layer projections.csv (current AVABENCH_ROOT or sibling AvaBench-Project)."""
    rel = Path("outputs/stage3_records/10_features") / model_key / "directions" / "projections.csv"
    candidates = [
        style.AVABENCH / rel,
        style.AVABENCH.parents[1] / "AvaBench-Project" / rel,
        Path(__file__).resolve().parents[3] / "AvaBench-Project" / rel,
    ]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(
        f"all-layer projections.csv not found for {model_key}; checked: " + ", ".join(str(p) for p in candidates)
    )


def layer_data() -> pd.DataFrame:
    rows = []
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
        n_test = int(test_l4[test_l4.layer == sel_layer][test_l4[test_l4.layer == sel_layer].label == "no_last"].shape[0])
        for setting, closed_lbl, open_lbl in LAYER_CONTRASTS:
            delta = scaled[closed_lbl] - scaled[open_lbl]
            for layer_idx, val in delta.items():
                rows.append(dict(
                    model=key, panel="layer", setting=setting, n=n_test, layer=int(layer_idx),
                    depth=int(layer_idx) / (n_layers - 1), mean=float(val),
                    selected_layer=sel_layer, band_end=sel_layer + band - 1, n_layers=n_layers,
                ))
    return pd.DataFrame(rows)


def read_data() -> pd.DataFrame:
    rows = []
    for key in MECH:
        layer = int(selection(key)["selected_layer"])
        directions = style.STAGE3 / "10_features" / key / "directions"
        source = directions / "projections.csv"  # all layers, full records only
        if not source.exists():  # avabench/ snapshot keeps the selected layer
            source = directions / f"projections_layer{layer}.csv"
        proj = pd.read_csv(source, usecols=["suite", "split", "label", "layer", "proj_done"])
        proj = proj[proj.layer == layer]
        train = proj[proj.split == "train"]
        not_done = train[((train.suite == "l4") & (train.label == "full_s3"))
                         | ((train.suite == "l3") & (train.label == "full_s2"))].proj_done.mean()
        done = train[((train.suite == "l4") & (train.label == "full_s4"))
                     | ((train.suite == "l3") & (train.label == "full_s3"))].proj_done.mean()
        test = proj[proj.split == "test"]
        for suite, label, text, _ in READ_ROWS:
            values = (test[(test.suite == suite) & (test.label == label)].proj_done - not_done) / (done - not_done)
            q1, med, q3 = np.percentile(values, [25, 50, 75])
            rows.append(dict(model=key, panel="read", setting=f"{suite}:{label}", n=len(values), layer=layer,
                             mean=values.mean(), q1=q1, median=med, q3=q3, ref_not_done=not_done, ref_done=done))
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
                values = {"none": entry[f"{name}:clamp:done:None"]["greedy_finish_base"],
                          "done": entry[f"{name}:clamp:done:None"]["greedy_finish_edited"],
                          "prog": entry[f"{name}:clamp:prog:None"]["greedy_finish_edited"],
                          "random": np.mean([entry[f"{name}:clamp:rand{r}:None"]["greedy_finish_edited"]
                                             for r in range(3)])}
            else:
                entry = s["t4"]
                values = {"none": entry[f"{name}:none"]["false_finish"],
                          "done": entry[f"{name}:clamp:done"]["false_finish"],
                          "prog": entry[f"{name}:clamp:prog"]["false_finish"],
                          "random": np.nan}
            for setting, value in values.items():
                rows.append(dict(model=key, panel="clamp", setting=f"{text}: {setting}", value=100 * value))
    return pd.DataFrame(rows)


def main() -> None:
    layers, read, add, clamp = layer_data(), read_data(), add_data(), clamp_data()
    fig = plt.figure(figsize=(style.TEXT_WIDTH, 4.30))
    ax_a = fig.add_axes([0.078, 0.590, 0.372, 0.295])
    ax_b = fig.add_axes([0.665, 0.590, 0.325, 0.295])
    ax_c = fig.add_axes([0.078, 0.095, 0.372, 0.295])
    ax_d = fig.add_axes([0.535, 0.095, 0.455, 0.295])
    offsets = {"qwen3.5-27b": 0.17, "qwen3-8b": -0.17}

    # (a) layer-wise emergence of closure shift
    ax_a.axhline(0, color=style.AXIS, lw=0.6, ls=(0, (2, 2)), zorder=1)
    style.hgrid(ax_a)
    band_cfg = {
        "qwen3.5-27b": ("27B\nL50–55", 0.14, 0.695),
        "qwen3-8b": ("8B\nL21–26", 0.10, 0.695),
    }
    for key in MECH:
        _, _, color, marker = style.model(key)
        sub_k3 = layers[(layers.model == key) & (layers.setting == "k3_closure")].sort_values("layer")
        sub_k2 = layers[(layers.model == key) & (layers.setting == "k2_closure")].sort_values("layer")
        n_l = int(sub_k3["n_layers"].iloc[0])
        sel_l = int(sub_k3["selected_layer"].iloc[0])
        end_l = int(sub_k3["band_end"].iloc[0])
        x0, x1 = sel_l / (n_l - 1), end_l / (n_l - 1)
        btext, balpha, by = band_cfg[key]
        ax_a.axvspan(x0, x1, color=color, alpha=balpha, lw=0, zorder=0)
        ax_a.text((x0 + x1) / 2, by, btext, ha="center", va="top", fontsize=style.SMALL - 0.9,
                  linespacing=0.95, color=color if key == "qwen3.5-27b" else style.MUTED)
        ax_a.plot(sub_k3["depth"], sub_k3["mean"], color=color, lw=style.LINE + 0.1, zorder=3)
        ax_a.plot(sub_k2["depth"], sub_k2["mean"], color=color, lw=style.LINE - 0.15, ls="--", alpha=0.82, zorder=2)
        sel_pt = sub_k3[sub_k3["layer"] == sel_l].iloc[0]
        ax_a.plot(sel_pt["depth"], sel_pt["mean"], marker=marker, color=color, ms=style.MARKER + 0.3,
                  ls="none", zorder=4)
    ax_a.set_xlim(-0.02, 1.02)
    ax_a.set_xticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax_a.set_xticklabels(["0.0", "0.25", "0.50", "0.75", "1.0"])
    ax_a.set_ylim(-0.06, 0.72)
    ax_a.set_yticks([0.0, 0.2, 0.4, 0.6])
    ax_a.set_xlabel("Normalized layer depth $l / (L{-}1)$")
    ax_a.set_ylabel("Closure shift $\\Delta s(\\mathbf{h})$")
    line_handles = [
        Line2D([], [], color=style.INK, lw=style.LINE + 0.1, ls="-", label="$k{=}3$: No last $-$ Full $s_3$"),
        Line2D([], [], color=style.INK, lw=style.LINE - 0.15, ls="--", alpha=0.85,
               label="$k{=}2$: First two $-$ No third"),
    ]
    ax_a.legend(handles=line_handles, loc="upper left", bbox_to_anchor=(0.0, 0.99),
                fontsize=style.SMALL - 0.5, handlelength=1.6, labelspacing=0.25)
    style.panel_title(ax_a, "a", "Layer-wise closure emergence")

    # (b) selected-layer readout
    ys, labels = [], []
    for pos, (suite, label, text, group) in enumerate(READ_ROWS):
        y = len(READ_ROWS) - 1 - pos - 0.6 * group
        ys.append(y)
        labels.append(text)
        if label in ("full_s3", "full_s4"):
            ax_b.axhspan(y - 0.45, y + 0.45, color=style.SHADE, lw=0, zorder=0)
        for key in MECH:
            _, _, color, marker = style.model(key)
            row = read[(read.model == key) & (read.setting == f"{suite}:{label}")].iloc[0]
            yy = y + offsets[key]
            ax_b.plot([row.q1, row.q3], [yy, yy], color=color, lw=1.0, solid_capstyle="butt", zorder=2)
            ax_b.plot(row["mean"], yy, marker=marker, color=color, ms=style.MARKER, ls="none", zorder=3)
    for ref in (0, 1):
        ax_b.axvline(ref, color=style.AXIS, lw=0.6, ls=(0, (2, 2)), zorder=1)
    ax_b.set_yticks(ys)
    ax_b.set_yticklabels(labels)
    ax_b.tick_params(axis="y", length=0)
    ax_b.spines["left"].set_visible(False)
    ax_b.set_ylim(min(ys) - 0.6, ys[0] + 0.6)
    ax_b.set_xlim(-0.35, 1.15)
    ax_b.set_xticks([0, 0.5, 1])
    ax_b.set_xticklabels(["0\nnot done", "0.5", "1\ndone"])
    ax_b.set_xlabel("Scaled projection $s(\\mathbf{h})$ on $\\mathbf{d}_{\\mathrm{done}}$", labelpad=1)
    style.panel_title(ax_b, "b", "Selected-layer readout")

    # (c) add, closed loop
    for key in MECH:
        _, _, color, marker = style.model(key)
        rows = add[add.model == key].sort_values("dose")
        ax_c.plot(rows.dose, rows.value, color=color, marker=marker, lw=style.LINE, zorder=3)
        for x, v in zip(rows.dose, rows.value):
            if v > 20:
                ax_c.annotate(f"{v:.1f}", (x, v), xytext=(-4, 3), textcoords="offset points", ha="right",
                              va="bottom", fontsize=style.SMALL - 0.3, color=style.INK)
    style.hgrid(ax_c)
    ax_c.set_xticks([0, 1, 2, 4])
    ax_c.set_xticklabels(["0", "1$\\times$", "2$\\times$", "4$\\times$"])
    ax_c.set_xlim(-0.3, 4.35)
    ax_c.set_ylim(-4, 82)
    ax_c.set_yticks([0, 20, 40, 60, 80])
    ax_c.set_xlabel("Added $\\mathbf{d}_{\\mathrm{done}}$ (local gap $\\alpha$)")
    ax_c.set_ylabel("First false completion (%)")
    style.panel_title(ax_c, "c", "Closed-loop add: L4 No third")

    # (d) clamp vs controls
    group_top = []
    for pos, (_, _, text) in enumerate(CLAMP_ROWS):
        y = len(CLAMP_ROWS) - 1 - pos
        group_top.append((y, text))
        if "Full chain" in text:
            ax_d.axhspan(y - 0.5, y + 0.38, color=style.SHADE, lw=0, zorder=0)
        for key in MECH:
            _, _, color, marker = style.model(key)
            get = lambda s: clamp[(clamp.model == key) & (clamp.setting == f"{text}: {s}")].value.iloc[0]
            yy = y + (0.02 if key == MECH[0] else -0.3)
            base, done, prog, rand = get("none"), get("done"), get("prog"), get("random")
            ax_d.plot([base, done], [yy, yy], color=style.NEUTRAL, lw=1.7, zorder=1, solid_capstyle="butt")
            ax_d.plot(base, yy, marker="o", ms=style.MARKER + 0.1, mfc="white", mec=color, mew=0.9,
                      ls="none", zorder=3)
            ax_d.plot(done, yy, marker=marker, ms=style.MARKER + 0.4, color=color, ls="none", zorder=4)
            ax_d.plot(prog, yy + 0.1, marker="x", ms=style.MARKER - 0.9, mew=0.75, color=style.MUTED, ls="none",
                      zorder=2)
            if not np.isnan(rand):
                ax_d.plot(rand, yy - 0.1, marker="+", ms=style.MARKER - 0.5, mew=0.75, color=style.MUTED,
                          ls="none", zorder=2)
    for y, text in group_top:
        ax_d.text(31, y + 0.24, text, ha="left", va="center", fontsize=style.SMALL, color=style.INK)
    ax_d.set_yticks([])
    ax_d.spines["left"].set_visible(False)
    ax_d.set_ylim(-0.55, len(CLAMP_ROWS) - 0.55)
    ax_d.set_xlim(30, 104)
    ax_d.set_xticks([40, 60, 80, 100])
    ax_d.grid(axis="x", color=style.GRID, lw=0.5)
    ax_d.set_xlabel("Finish / false completion (%)", labelpad=1)
    style.panel_title(ax_d, "d", "Clamp vs. controls: No last & Full")

    handles = style.model_handles(MECH, line=False) + [
        Line2D([], [], ls="none", marker="o", ms=style.MARKER, mfc="white", mec=style.MUTED, label="no edit"),
        Line2D([], [], ls="none", marker="x", ms=style.MARKER - 0.6, mew=0.8, color=style.MUTED,
               label="$\\mathbf{d}_{\\mathrm{prog}}$ control"),
        Line2D([], [], ls="none", marker="+", ms=style.MARKER - 0.2, mew=0.8, color=style.MUTED,
               label="random control")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.51, 0.992), ncol=5, columnspacing=1.3)

    out = pd.concat([layers, read, add, clamp], ignore_index=True)
    style.save(fig, "fig_mechanism", out)


if __name__ == "__main__":
    main()
