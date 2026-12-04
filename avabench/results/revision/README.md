# Compact revision results

This directory holds the compact tables of the revision matrix: five active models, 7,160 interactions each. They were generated from `outputs/revision_full/` by

```bash
python3 analysis/revision_compare.py --out outputs/revision_full/analysis/revision_compare.md --csv-dir results/revision
```

The interpretation is in `outputs/revision_full/ANALYSIS.md`. Models appear in run order: deepseek-v4.1-flash, glm-5.3, qwen3.5-27b, gpt-6-luna, claude-haiku-5-5 (December retest).

| File | Rows | Contents |
|---|---:|---|
| `condition_summary.csv` | 100 | One row per model × family × condition (5 × 20): `n`, `final_correct`, `first_false_finish`, `first_unavailable` (proportions) and `mean_turns` |
| `contrasts.csv` | 65 | One row per pre-registered contrast × model (13 × 5): `diff` (a − b, proportion), `ci_low` / `ci_high` (95% cluster bootstrap over operations, 2,000 resamples, seed 0) and `p_mcnemar` (exact, paired by task) |
| `decoy_exposure.csv` | 10 | Semantic decoy conditions: how often the decoy was called, accuracy when it was called and when it was not, and false finishes after a decoy |
| `recovery_usage.csv` | 5 | Share of first false finishes later corrected (L4, L3), plus mean prompt and completion tokens, cached share and turns per interaction |

Bootstrap intervals use one seeded random stream shared across models. Adding a model can change interval endpoints for the other models, but does not change their point estimates or exact paired tests.

Definitions:
- **First commitment:** the first `finish` or `unavailable` call.
- **First false finish:** a first commitment that claims completion (`false_finish` or `finish_bad_reference`) although the goal was not reached.
- **Final correct:** completion when the goal is reachable, a correct unavailability report when it is not.

Condition IDs follow `environments/README.md`. For example, `sub-operations-random` is No middle and `sub-operations-first-two` is First two (k = 2).
