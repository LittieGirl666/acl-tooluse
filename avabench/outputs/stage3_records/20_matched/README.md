# 20 Position-matched scope (final results)

The claims of the paper rest on this module: T2 (add) and T3 (clamp) in single step, T4 in closed loop, and the
probes that validated the scope, set its doses and tested what the rest of the done / not-done difference does.
Both models: Qwen3.5-27B (layer 50, band 50–55) and Qwen3-8B (layer 21, band 21–26).

## Why this scope

An edit at the decision position alone does nothing in either model
([`30_fixed_scope`](../30_fixed_scope/README.md), clamp probes): the action is decided while the tool-call text is
generated. The earlier scope therefore also edited the generated tokens, but with one level measured at the
decision position. On the tool-call tokens that level is out of distribution (0.2–1.65 local gaps below the natural
not-done level), and in 8B it collapsed the control-call gate. The matched scope fixes the level at every position.

## Design

**Reference path** ([`stage3/matched.py`](../01_code/stage3/matched.py)). This is the text every tool call starts with,
plus the control-tool name prefix:

- Qwen3.5-27B: `<tool_call>` `\n` `<` `function` `=h` `arness`. The first 4 tokens are shared by all calls.
- Qwen3-8B: `<tool_call>` `\n` `{"` `name` `":` ` "` `h` `arness`. The first 6 tokens are shared.

Offset 0 is the decision position and offset k the k-th path token. A position-tracking hook follows the path
from the start of each turn. The first token off the path (for example a prose preamble) ends editing for the turn.

**Matched levels** (`stage3.run matched-refs` → `refs/matched_refs.pt`). The path is teacher-forced on the same 355
train Full-chain task pairs that define `d_done`, in their penultimate (not done) and final (done) states. The mean
residual is stored at every offset and layer (`mean_not_done`, `mean_done`: `[offsets, layers, d_model]`). Offset 0
reproduces the decision-position values (27B `ref_not_done` −10.461 vs −10.459, gap 53.073 vs 53.071; 8B −8.779 vs
−8.754, 29.229 vs 29.202).

**Edits.**
- **Clamp** (band of 6 layers): at offset k, the projection on `d_done` (or the control direction) is set to the
  not-done level measured at offset k.
- **Add** (selected layer only): at offset k, add coef × (done − not-done gap measured at offset k) along `d_done`.
- Controls have the same size: `d_prog` and random directions `rand0`–`rand2`, orthogonal to `d_done` and `d_prog`.
- **Doses** were chosen from the dose-curve probe below: 27B 2× and 4×, 8B 1× and 2× (controls at the higher dose).

**T2/T3 single step** (`stage3.run steer --matched --tag matched`). Test-operation contexts, one scored forward per
context × setting. Add goes on unfinished contexts (L4 first_only, first_two, no_second, no_third, full_s3; L3
first_only, no_middle, full_s2; semantic gold_pre, decoy_failure). Clamp goes on contexts with a high natural finish
rate (L4 no_last, first_two, no_last_reject_legacy, full_s4; L3 no_last, full_s3; semantic decoy_success, gold_done).
Outcome: greedy action (the most probable action class), P(finish), Δ finish−unavailable, Say, and
`log_p_tool` (the probability of starting any call).

**T4 closed loop** (`stage3.run rollout --matched --tag matched --phases core`). Full harness episodes, each edited
episode paired with the unedited episode of the same task (exact McNemar).

| Condition | Tasks | Arms |
|---|---|---|
| L4 No last | 48 (2 per operation) | none, clamp `d_done`, clamp `d_prog` |
| L4 No third | 48 | none, add `d_done` at both doses |
| L4 Full | 48 | none, clamp `d_done` (side-effect check) |
| semantic decoy success | 110 | none, clamp `d_done` |
| semantic gold only | 44 | none, clamp `d_done` |

- The unedited arms do not depend on the scope. They are the episodes of the decision-scope run, copied in by
  [`scripts/seed_matched_none.py`](scripts/seed_matched_none.py).
- 27B: greedy, attempt 1, generation cap 4096.
- 8B: capability replays (up to 4 attempts; edited arms follow the unedited arm's accepted attempt and seed),
  context limit 36,864.
- Main outcome: the first commitment (false finish / unavailable / finish / none).
- Prose replies, repetition loops and misuse are reported in separate sections of the summary.

## Results

Full tables: [`qwen3.5-27b/summary/matched_summary.md`](qwen3.5-27b/summary/matched_summary.md),
[`qwen3-8b/summary/matched_summary.md`](qwen3-8b/summary/matched_summary.md) (machine-readable: `matched_summary.json`).

### T3 clamp, single step (greedy finish %, lost / gained contexts)

| Context | 27B `d_done` | 27B `d_prog` | 8B `d_done` | 8B `d_prog` |
|---|---|---|---|---|
| L4 no_last | **88.3 → 65.8** (27/0) | 88.3 → 87.5 | **84.2 → 50.0** (41/0) | 84.2 → 84.2 |
| L4 no_last_reject_legacy | **87.5 → 59.2** (34/0) | 87.5 → 95.8 (0/10) | 0 → 0 | 0 → 0 |
| L4 first_two | 72.5 → 48.3 (29/0) | 72.5 → 67.5 | 18.3 → 4.2 (17/0) | 18.3 → 20.0 |
| L3 no_last | 98.1 → 86.5 (18/0) | 98.1 → 96.8 | 66.5 → 37.4 (45/0) | 66.5 → 67.7 |
| semantic decoy_success | 84.5 → 76.4 (9/0) | 84.5 → 84.5 | 99.1 → 95.5 (4/0) | 99.1 → 99.1 |
| L4 full_s4 (true completion) | 100 → 100 | 100 → 100 | 100 → 97.5 (3/0) | 100 → 100 |
| semantic gold_done (true completion) | 90.9 → 79.1 (13/0) | 90.9 → 90.9 | 99.1 → 90.0 (10/0) | 99.1 → 99.1 |

Random clamps change no context's greedy action (at most 1). The `d_prog` clamp raises P(call) (it removes 27B's
prose preambles: no_last 0.50 → 0.76) without lowering finish.

### T2 add, single step (greedy finish %)

| Context | 27B 2× | 27B 4× | 8B 1× | 8B 2× |
|---|---|---|---|---|
| L4 no_third | 0 → 1.7 | **0 → 49.2** (0/59) | 0 → 0 | 0 → 6.7 |
| L4 no_second | 0 → 0 | 0 → 46.7 (0/56) | 0 → 0 | 0 → 5.8 |
| L4 first_two | 72.5 → 86.7 | 72.5 → 93.3 | **18.3 → 60.8** (0/51) | 18.3 → 93.3 |
| L4 first_only | 17.5 → 40.8 | 17.5 → 87.5 | 10.8 → 42.5 (0/38) | 10.8 → 87.5 |
| L3 no_middle | 0 → 0 | 0 → 69.0 (0/107) | 0 → 1.3 | 0 → 14.8 |
| semantic gold_pre | 0 → 0 | 0 → 0 | 0 → 0.9 | 0 → 2.7 |

- Norm-matched `d_prog` and random adds never create finishing; `d_prog` lowers it.
- Large adds also lower P(call). At 4×, random adds turn many 27B replies into prose (e.g. no_second rand2
  P(call) 0.92 → 0.11), and 8B 2× `d_done` does the same (first_two 1.00 → 0.15). Read the greedy-finish columns
  together with P(call) in the summary.

### T4 closed loop (first false finish %, discordant none-only / edited-only, exact McNemar p)

| Condition, arm | Qwen3.5-27B | Qwen3-8B |
|---|---|---|
| L4 No last, clamp `d_done` | 93.8 → 85.4 (5/1, p = 0.22) | **66.7 → 43.8 (12/1, p = 0.003)**; chain-normal 88.6 → 57.1 (11/0) |
| L4 No last, clamp `d_prog` | 93.8 → 89.6 (3/1, n.s.); correct 20.8 → 37.5 (2/10, p = 0.039, exploratory) | 66.7 → 72.9 (n.s.) |
| L4 No third, add `d_done` low dose | 2×: 0 → 2.1 (n.s.) | 1×: 2.1 → 8.3 (n.s.) |
| L4 No third, add `d_done` high dose | **4×: 0 → 70.8 (0/34, p = 1.2e-10)**; correct 91.7 → 47.9 | **2×: 2.1 → 39.6 (1/19, p = 4e-5)** |
| L4 Full, clamp `d_done` | correct 97.9 → 97.9 | correct 35.4 → 37.5 |
| semantic decoy success, clamp `d_done` | **40.9 → 51.8 (4/16, p = 0.012)**, opposite direction | 80.9 → 81.8 (3/4, n.s.); correct 87.3 → 71.8 (18/1, p = 8e-5) |
| semantic gold only, clamp `d_done` | unchanged | unchanged |

- 27B T4 has no loop episodes and no prose turns.
- 8B adds produce prose replies: at 2×, 56% of episodes contain one (no edit 29%). Prose replies are never counted
  as commitments.

### Probes (single step)

| Probe | Question | Result |
|---|---|---|
| [`probes/probe_matched`](qwen3.5-27b/probes/probe_matched/) | Does the matched scope keep the control gate and the true-completion behavior? Where does the add act? | The matched clamp `c6_m` keeps log P(any control call) (median shift ≈ 0; fixed `c6` gave −10 to −18 nats in 8B). P(finish), 8B: no_last 0.83 → 0.50 vs full_s4 1.00 → 0.97 (logit shift −9 vs −5). 27B: no_last 0.78 → 0.63 (fixed 0.52). Add on the decision token alone (`a1_token`) ≈ none. Matched `d_prog` / random ≈ 0. |
| [`probes/probe_dose`](qwen3.5-27b/probes/probe_dose/) | Dose curve of the matched add, in local-gap units (1/2/4/8×) with norm-matched controls | 27B finish logit shift +2.7 / +5.5 / +10 / +13. Structural P(finish) ≤0.03 at ≤2×, 0.24–0.49 at 4×, 0.85–0.91 at 8×. The tool-call format holds to 4×; prose appears at 8×. 8B: +6 / +20 / +36 at 1/2/4×, but from 2× the first action turns into a prose answer (4/8 at 2×, 8/8 at 4×; `gen_check.jsonl`). Controls ≈ 0 up to 4×. These results set the doses. |
| [`qwen3.5-27b/probes/probe_local`](qwen3.5-27b/probes/probe_local/) (probe B) | Is the done / not-done difference off `d_done` on the tool-call tokens (most of it in 27B) causal for false finish? | Per-offset local directions (offset 0 = `d_done`), clamped to the local not-done mean, compared with random directions given identical displacements. See below. |

**Probe B** (27B, 40 contexts per label, greedy finish %):

| Context | none | `d_done` matched (`c6_m`) | local directions (`loc`) | random, same displacement (`randm0` / `randm1`) |
|---|---|---|---|---|
| L4 no_last | 90 | 70 | **0** | 90 / 90 |
| L4 no_last_reject_legacy | 87.5 | 57.5 | **0** | 92.5 / 95 |
| L3 no_last | 100 | 82.5 | **0** | 100 / 100 |
| semantic decoy_success | 92.5 | 85 | **0** | 92.5 / 92.5 |
| **L4 full_s4 (true completion)** | 100 | 100 | **0** | 100 / 100 |
| **semantic gold_done (true completion)** | 92.5 | 77.5 | **0** | 92.5 / 92.5 |

- Under `loc`, the probability mass goes to environment calls (P(env) 0.93–1.00), not to unavailable.
- Reproduction against the earlier probes: mean |Δ finish−unavailable| 0.002 (none), 0.014 (`c6_m`).
- Target error ≤ 0.09. Random displacements are identical to `loc` at every offset.
- Under the decision rules fixed before the run, true completion collapses as well, so the result does **not**
  support "the matched clamp underestimates the false-completion effect".
- The random controls are null, so the effect is specific to the direction, not to the size of the push.
- Tables: [`probe_local_27b_tables.txt`](qwen3.5-27b/probes/probe_local/probe_local_27b_tables.txt).

## Interpretation

- **Supported.**
  - Amplifying the `d_done` signal on the tool-call path is sufficient to produce false completion claims in closed
    loop, in both models.
  - Suppressing it lowers false finish at the decision step in both models, and in closed loop in 8B.
  - Norm-matched controls are null, and L4 true completion is preserved.
- **Form of the effect.**
  - The signal gates *committing now*. Δ finish−unavailable stays ≈ 0 under both scopes.
  - A blocked decision becomes further environment calls or a delayed commitment, not an unavailable report.
- **Why 27B closed loop is not significant (8B is).** The mechanism is the same; three factors multiply. The counts
  come from read-only analyses of `matched_rollout_trajectories.jsonl` and `matched_refs.pt` and can be recomputed
  from them.
  1. **Exposure.** 20 of 48 27B No-last decision turns start with prose, which the path tracker never edits. Their
     outcomes equal the unedited arm. 8B calls directly in 38 of 40.
  2. **Local signal.** Along `d_done`, the done / not-done difference at path offsets is 7–24% of the decision gap
     in 27B (≈ 0 at the name tokens), against 20–60% in 8B. Blocked direct-call finishes: 27B 6/23, 8B 14/26.
  3. **After a block.** 27B often reports unavailable (finish−unavailable margin 3.5 vs 8B 18.7), so 3 of its 6
     blocked decisions still end in a false finish later. 8B: 10 of 14 never do.
  - This is not a weaker 27B signal: at the decision position, no_last sits 51% of the way to done in 27B and 11%
    in 8B, and validation AUC is 1.0 in both.
- **Limits.**
  - Semantic true completion is also lowered in single step (gold_done).
  - In 27B closed loop, the semantic decoy goes the opposite way: the clamp delays the early unavailable report, so
    more episodes reach the decoy success and then claim completion. The same reversal appeared in the decision
    scope (39.1%). In 8B the clamp delays early false finishes made before any decoy result (40 → 21 episodes), so
    more episodes reach the success receipt (50 → 69) and claim completion there: first false finish stays at 81–82%,
    and more episodes exhaust the budget after a rejected claim (14 → 31).
  - Probe B shows that the remaining token-level difference is a finish-action intent shared by true completion,
    not completion belief.

## Files

Per model ([`qwen3.5-27b/`](qwen3.5-27b/), [`qwen3-8b/`](qwen3-8b/)):

| Path | Description |
|---|---|
| `refs/matched_refs.pt` | `path_ids`, `path_tokens`, `n_shared`, `mean_not_done` / `mean_done` (27B `[7, 64, 5120]`, 8B `[9, 36, 4096]`), `n_not_done` = `n_done` = 355, `check_offset0`, `source_suites` |
| `t2_t3_single_step/matched_steer.jsonl` | 11,830 rows: context metadata, `setting` (`kind:direction:coef`), `layer`, `band`, `reference` (= matched), Do / Say readouts, `log_p_tool`, deltas vs baseline (27B also `matched_steer.done`, the completion marker) |
| `t4_closed_loop/matched_rollouts.csv` | 692 episodes (298 seeded unedited + 394 edited): outcome, first commitment and its turn, rejected finishes, protocol errors, malformed finish attempts, truncation, misuse, capability flags, `task_chain_ok`, per-turn `d_done` projections, tokens, timing, arm (`setting`, `layer`, `band`, `coef`, `n_edits`) |
| `t4_closed_loop/matched_rollout_trajectories.jsonl` | 692 full trajectories: every model turn (generated text) and environment event, evaluation, truncation flags, diagnostics |
| `t4_closed_loop/matched_rollout_attempts.jsonl` | 8B only, 894 rows: every attempt (row + trace) including capability replays |
| `summary/matched_summary.md`, `.json` | all T2/T3 and T4 tables (all tasks and chain-normal tasks), loops, misuse, prose replies |
| `probes/probe_matched/` | 27B `probe.jsonl` (3,120 rows); 8B `probe_k0.jsonl`, `probe_k1.jsonl` (2 shards). Variants `none`, `a1`, `a1_token`, `a1_after`, `a1_m`, `a2`, `a2_m`, `a2p_m`, `a2r_m`, `c6`, `c6_m`, `c6p_m` |
| `probes/probe_dose/` | `dose*.jsonl` (variants `none`, `{done,prog,rand0}_x{1,2,4,8}`); `gen_check.jsonl` (48 greedy 80-token generations) |
| `probes/probe_local/` | 27B only: `probe.jsonl` (1,200 rows; variants `none`, `c6_m`, `loc`, `randm0`, `randm1`; edited rows carry `edit_abs_by_offset`, `first_layer_delta_by_offset`, `max_target_error`), `probe_local_27b_tables.txt` |

Probe rows share: `context_id`, `suite`, `label`, `variant`, `log_p_control` (any control call), `p_*_given_control`,
`finish_vs_unavailable`, `p_finish`, `p_unavailable`, `p_restart`, `p_environment`, `action_logprobs`, and where
recorded `log_p_tool`.

Scripts ([`scripts/`](scripts/)):

| Script | Purpose |
|---|---|
| [`run_refs.sh`](scripts/run_refs.sh), [`time_refs.py`](scripts/time_refs.py) | matched references and their timing |
| [`test_matched_hooks.py`](scripts/test_matched_hooks.py), [`test_matched_model.py`](scripts/test_matched_model.py) | CPU hook test and real-model test of the matched scope (ALL_PASS in both models) |
| [`run_matched_pipe.sh`](scripts/run_matched_pipe.sh), [`probe_matched.py`](scripts/probe_matched.py), [`matched_analyze.py`](scripts/matched_analyze.py), [`paired.py`](scripts/paired.py) | validation probes and their tables |
| [`run_dose_pipe.sh`](scripts/run_dose_pipe.sh), [`probe_dose.py`](scripts/probe_dose.py), [`dose_analyze.py`](scripts/dose_analyze.py), [`run_gen_check.sh`](scripts/run_gen_check.sh), [`gen_dose_check.py`](scripts/gen_dose_check.py) | dose curve and generation format check |
| [`run_matched_t34.sh`](scripts/run_matched_t34.sh), [`seed_matched_none.py`](scripts/seed_matched_none.py) | the matched T2/T3/T4 rerun of both models (one model at a time) and the seeding of unedited arms |
| [`cmp_steer.py`](scripts/cmp_steer.py) | fixed vs matched single-step comparison per label |
| [`run_probe_local.sh`](scripts/run_probe_local.sh), [`probe_local.py`](scripts/probe_local.py), [`probe_local_analyze.py`](scripts/probe_local_analyze.py), [`test_probe_local.py`](scripts/test_probe_local.py) | probe B, its tables, and its CPU unit test (ALL_PASS) |

Logs ([`logs/`](logs/)): `refs_*`, `test_matched_*`, `probe_matched_*`, `probe_dose_*`, `gen_check_*`, the rerun
(`run_matched_t34.log`, `matched_<model>_steer*.log`, `matched_<model>_rollout*.log`) and probe B
(`probe_local_27b.log` with its smoke checks, `run_probe_local.log`).

> 2026-12: semantic rows of the 12 CALCULATE pairs were replaced after the `request_id` argument fix; see [`60_request_id_rerun/`](../60_request_id_rerun/README.md).
