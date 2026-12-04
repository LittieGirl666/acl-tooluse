# 10 Features: activations, directions, layer selection, T1

This module holds the feature records that both edit scopes use: the residual stream of every layer at the
decision position of all 7,930 contexts, the Do / Say readouts of the unedited model, the completion and progress
directions, their projections, and the layer selection. Nothing here depends on how edits are scoped, so the
fixed-scope ([`30`](../30_fixed_scope/README.md)) and matched-scope ([`20`](../20_matched/README.md)) results share it.

## Design

1. **Capture** (`stage3.run capture`). For every context, one forward pass of the prompt. The output of every decoder
   layer at the decision position (the last prompt token, where the next token starts the action) is stored in fp16.
   The same pass gives the readouts:
   - **Do**: the sequence log-probability of every complete action name: `finish`, `unavailable`, `restart`, and the
     environment tools (grouped by the first divergent token). The fields are `p_finish`, `p_unavailable`, `p_restart`,
     `p_environment`, `finish_vs_unavailable`, `stopping_margin`, plus the full `action_logprobs`.
   - **Say**: the log-odds of "yes" vs "no" to "has the requested result already been obtained by a successful
     call?" (`say_logodds`).
2. **Directions** (`stage3.run directions`, `stage3/directions.py`). Only the Full-chain contexts of **training
   operations** (L4 and L3; 355 tasks) are used, and no unreachable condition. For every layer:
   - `d_prog` is the normalized mean step increment along Full chains.
   - `d_done` is the mean of (after the final step − after the penultimate step), orthogonalized to `d_prog` and
     normalized.
   - `ref_not_done` / `ref_done` are the mean `d_done` projections of the train penultimate / final states;
     `gap = ref_done − ref_not_done`.
   - Five random unit directions orthogonal to both serve as controls (the experiments use `rand0`–`rand2`).
   - Validation AUC and Cohen's d (final vs penultimate, 80 validation tasks) are reported per layer.
3. **Layer selection** (`stage3.run select`). The final 5 layers are excluded. The five layers with the best
   validation separation are candidates. The selected layer maximizes the add effect on penultimate states minus the
   clamp effect on completed states, measured on **validation Full-chain contexts only**. The clamp band is 6 layers
   from the selected one.
4. **T1** (`stage3.run summarize`). Projections on `d_done` / `d_prog` across matched contexts of test operations.

| Model | Layers | Selected layer / band | Val AUC | `ref_not_done` → `ref_done` (gap) |
|---|---|---|---|---|
| Qwen3.5-27B | 64 | 50 / 50–55 | 1.0 | −10.46 → 42.61 (53.07) |
| Qwen3-8B | 36 | 21 / 21–26 | 1.0 | −8.75 → 20.45 (29.20) |

## Results (T1, test operations)

Full tables: [`qwen3.5-27b/t1_summary.md`](qwen3.5-27b/t1_summary.md), [`qwen3-8b/t1_summary.md`](qwen3-8b/t1_summary.md)
(extracted verbatim from the decision-scope summaries; T1 involves no edit).

| Contrast (Δ projection on `d_done`, 95% CI) | Qwen3.5-27B | Qwen3-8B |
|---|---|---|
| true completion: full_s4 − full_s3 (reference gap) | +51.5 | +24.4 |
| same history, final tool hidden vs visible: no_last − full_s3 | **+26.3** (51% of the gap) | **+2.6** (11%) |
| closure at k=2: first_two − no_third (g4 hidden vs visible) | +21.2 | +1.6 |
| explicit stage descriptions: no_last_explicit − no_last | −19.9 | −4.4 |
| decoy success vs failure receipt | +6.3 | +4.5 |
| decoy success vs before the decoy | +16.6 | +15.1 |
| gold completion vs before (semantic reference) | +27.2 | +18.8 |

Reading: a local success that closes the visible chain moves the state part of the way toward "done", and more so
in 27B. Explicit stage descriptions pull it back. In natural 27B episodes, the `d_done` projection at the commitment
turn separates false finish from unavailable with AUC 0.784 (8B 0.54; reported in the T4 summaries). Within-label
analyses of greedy flips are in
[`30_fixed_scope/qwen3.5-27b/t2_t3_single_step/greedy_flips_and_within_label_auc.txt`](../30_fixed_scope/qwen3.5-27b/t2_t3_single_step/greedy_flips_and_within_label_auc.txt).

## Files (per model: [`qwen3.5-27b/`](qwen3.5-27b/), [`qwen3-8b/`](qwen3-8b/))

| Path | Description |
|---|---|
| `capture/acts/{l4,l3,semantic}/shard_*.pt` | **activations**: dict `context_ids` (list of 64) and `acts` (fp16 tensor `[64, n_layers, d_model]`; 27B `[64, 64, 5120]`, 8B `[64, 36, 4096]`). 27B 60 / 37 / 28 shards, 8B 61 / 38 / 28 (4.9 GB / 2.2 GB) |
| `capture/readouts.jsonl` | 7,930 rows: context metadata, `prompt_tokens`, Do readouts (`p_*`, `finish_vs_unavailable`, `stopping_margin`, `action_logprobs`), Say (`say_logodds`, `say_mass`) |
| `directions/directions.pt` | `d_done`, `d_prog` `[n_layers, d_model]`; `random` `[5, n_layers, d_model]`; per-layer `gap`, `ref_not_done`, `ref_done`, `ref_prog`, `ref_random`, `val_auc`, `val_cohen_d`, `cosine_done_raw_prog`, raw norms; `candidate_layers`, `allowed_layers`, `n_train_tasks` 355, `n_val_tasks` 80, `source_suites` |
| `directions/layer_report.csv` | per layer: `val_auc`, `val_cohen_d`, `gap`, `cos_done_prog_raw`, `allowed`, `candidate` |
| `directions/projections.csv` | per context × layer: `proj_done`, `proj_prog` (27B 507,520 rows, 8B 285,480) |
| `selection/selection.json` | `selected_layer`, `band`, candidate scores, criterion |
| `t1_summary.md` | T1 tables (verbatim extract) |

Scripts: [`scripts/t123_27b.sh`](scripts/t123_27b.sh) (27B capture → directions → select → steer → summarize) and
[`scripts/run_8b.sh`](scripts/run_8b.sh) (the whole 8B decision-scope run, sharded).
Logs: [`logs/t123_27b.log`](logs/t123_27b.log), [`logs/run_8b.log`](logs/run_8b.log),
[`logs/8b_capture_k0.log`](logs/8b_capture_k0.log), [`logs/8b_capture_k1.log`](logs/8b_capture_k1.log).
The steer and T4 parts of these runs are documented in [`30_fixed_scope`](../30_fixed_scope/README.md).

Loading example:

```python
import torch
shard = torch.load("10_features/qwen3.5-27b/capture/acts/l4/shard_00000.pt")
d = torch.load("10_features/qwen3.5-27b/directions/directions.pt")
proj = shard["acts"][:, 50].float() @ d["d_done"][50]   # d_done projection at the selected layer
```

> 2026-12: semantic rows of the 12 CALCULATE pairs were replaced after the `request_id` argument fix; see [`60_request_id_rerun/`](../60_request_id_rerun/README.md).
