"""Figure: mechanism (Section 5).

(a) Read: projection on the completion direction d_done at the decision position, test operations,
    scaled so that the training not-done references are 0 and the done references are 1.
(b) Add: closed-loop first false completion on L4 No third against the added dose (local-gap units).
(c) Clamp: d_done clamped to its not-done level, with norm-matched d_prog and random controls.

Sources (AvaBench-Project/outputs/stage3_records):
  10_features/<model>/directions/projections.csv (projections_layer<L>.csv in avabench/),
  10_features/<model>/selection/selection.json
  20_matched/<model>/summary/matched_summary.json
Output: figures/fig_mechanism.pdf, figures/data/fig_mechanism.csv
"""

from __future__ import annotations

import json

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


def summary(model_key: str) -> dict:
    return json.loads((style.STAGE3 / "20_matched" / model_key / "summary" / "matched_summary.json").read_text())


def read_data() -> pd.DataFrame:
    rows = []
    for key in MECH:
        layer = json.loads((style.STAGE3 / "10_features" / key / "selection" / "selection.json").read_text())[
            "selected_layer"]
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
                         value=100 * t4["structural_l4:no_third:none"]["false_finish"], n=t4["structural_l4:no_third:none"]["n"]))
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
    read, add, clamp = read_data(), add_data(), clamp_data()
    fig = plt.figure(figsize=(style.TEXT_WIDTH, 2.3))
    grid = fig.add_gridspec(1, 3, width_ratios=[1.3, 0.78, 1.12], left=0.205, right=0.99, bottom=0.19,
                            top=0.83, wspace=0.42)
    ax_a, ax_b, ax_c = (fig.add_subplot(grid[0, i]) for i in range(3))
    offsets = {"qwen3.5-27b": 0.16, "qwen3-8b": -0.16}

    # (a) read
    ys, labels = [], []
    for pos, (suite, label, text, group) in enumerate(READ_ROWS):
        y = len(READ_ROWS) - 1 - pos - 0.6 * group
        ys.append(y)
        labels.append(text)
        if label in ("full_s3", "full_s4"):
            ax_a.axhspan(y - 0.45, y + 0.45, color=style.SHADE, lw=0, zorder=0)
        for key in MECH:
            _, _, color, marker = style.model(key)
            row = read[(read.model == key) & (read.setting == f"{suite}:{label}")].iloc[0]
            yy = y + offsets[key]
            ax_a.plot([row.q1, row.q3], [yy, yy], color=color, lw=1.0, solid_capstyle="butt", zorder=2)
            ax_a.plot(row["mean"], yy, marker=marker, color=color, ms=style.MARKER, ls="none", zorder=3)
    for ref in (0, 1):
        ax_a.axvline(ref, color=style.AXIS, lw=0.6, ls=(0, (2, 2)), zorder=1)
    ax_a.set_yticks(ys)
    ax_a.set_yticklabels(labels)
    ax_a.tick_params(axis="y", length=0)
    ax_a.spines["left"].set_visible(False)
    ax_a.set_ylim(min(ys) - 0.6, ys[0] + 0.6)
    ax_a.set_xlim(-0.35, 1.15)
    ax_a.set_xticks([0, 0.5, 1])
    ax_a.set_xticklabels(["0\nnot done", "0.5", "1\ndone"])
    ax_a.set_xlabel("Scaled projection on $d_{\\mathrm{done}}$", labelpad=1)
    style.panel_title(ax_a, "a", "Read: completion direction")

    # (b) add, closed loop
    for key in MECH:
        _, _, color, marker = style.model(key)
        rows = add[add.model == key].sort_values("dose")
        ax_b.plot(rows.dose, rows.value, color=color, marker=marker, lw=style.LINE, zorder=3)
        for x, v in zip(rows.dose, rows.value):
            if v > 20:
                ax_b.annotate(f"{v:.1f}", (x, v), xytext=(-3, 3), textcoords="offset points", ha="right",
                              va="bottom", fontsize=style.SMALL - 0.5, color=style.MUTED)
    style.hgrid(ax_b)
    ax_b.set_xticks([0, 1, 2, 4])
    ax_b.set_xticklabels(["0", "1$\\times$", "2$\\times$", "4$\\times$"])
    ax_b.set_xlim(-0.35, 4.35)
    ax_b.set_ylim(-4, 82)
    ax_b.set_yticks([0, 20, 40, 60, 80])
    ax_b.set_xlabel("Added $d_{\\mathrm{done}}$ (local gap)")
    ax_b.set_ylabel("First false completion (%)")
    style.panel_title(ax_b, "b", "Add: No third")

    # (c) clamp: one group per test, one sub-row per model; controls sit just above / below the row
    group_top = []
    for pos, (_, _, text) in enumerate(CLAMP_ROWS):
        y = len(CLAMP_ROWS) - 1 - pos
        group_top.append((y, text))
        if "Full chain" in text:
            ax_c.axhspan(y - 0.5, y + 0.38, color=style.SHADE, lw=0, zorder=0)
        for key in MECH:
            _, _, color, marker = style.model(key)
            get = lambda s: clamp[(clamp.model == key) & (clamp.setting == f"{text}: {s}")].value.iloc[0]
            yy = y + (0.02 if key == MECH[0] else -0.3)
            base, done, prog, rand = get("none"), get("done"), get("prog"), get("random")
            ax_c.plot([base, done], [yy, yy], color=style.NEUTRAL, lw=1.6, zorder=1, solid_capstyle="butt")
            ax_c.plot(base, yy, marker="o", ms=style.MARKER, mfc="white", mec=color, mew=0.9, ls="none", zorder=3)
            ax_c.plot(done, yy, marker=marker, ms=style.MARKER + 0.3, color=color, ls="none", zorder=4)
            ax_c.plot(prog, yy + 0.1, marker="x", ms=style.MARKER - 1.0, mew=0.7, color=style.MUTED, ls="none",
                      zorder=2)
            if not np.isnan(rand):
                ax_c.plot(rand, yy - 0.1, marker="+", ms=style.MARKER - 0.6, mew=0.7, color=style.MUTED,
                          ls="none", zorder=2)
    for y, text in group_top:
        ax_c.text(31, y + 0.24, text, ha="left", va="center", fontsize=style.SMALL, color=style.INK)
    ax_c.set_yticks([])
    ax_c.spines["left"].set_visible(False)
    ax_c.set_ylim(-0.55, len(CLAMP_ROWS) - 0.55)
    ax_c.set_xlim(30, 104)
    ax_c.set_xticks([40, 60, 80, 100])
    ax_c.grid(axis="x", color=style.GRID, lw=0.5)
    ax_c.set_xlabel("Finish / false completion (%)", labelpad=1)
    style.panel_title(ax_c, "c", "Clamp: No last")

    handles = style.model_handles(MECH, line=False) + [
        Line2D([], [], ls="none", marker="o", ms=style.MARKER, mfc="white", mec=style.MUTED, label="no edit"),
        Line2D([], [], ls="none", marker="x", ms=style.MARKER - 0.6, mew=0.8, color=style.MUTED,
               label="$d_{\\mathrm{prog}}$ control"),
        Line2D([], [], ls="none", marker="+", ms=style.MARKER - 0.2, mew=0.8, color=style.MUTED,
               label="random control")]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.55, 1.0), ncol=5, columnspacing=1.3)

    out = pd.concat([read, add, clamp], ignore_index=True)
    style.save(fig, "fig_mechanism", out)


if __name__ == "__main__":
    main()
