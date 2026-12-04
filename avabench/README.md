# AvaBench core results

This folder holds the part of the AvaBench-Project records that the paper uses, about 20 MB of the
12 GB of full records. Paths mirror the AvaBench-Project root, so `avabench/outputs/revision_full/glm-5.3/semantic_cases.csv`
is a copy of `AvaBench-Project/outputs/revision_full/glm-5.3/semantic_cases.csv`.

Do not edit these files by hand. `scripts/sync_data.py` writes them, and `scripts/push.sh` runs it before every push.
`MANIFEST.sha256` lists every file; `PROVENANCE.json` records each file's source, whether the source project's own
manifest lists it, and the inputs of derived files.

| Path | Contents | Used for |
|---|---|---|
| `data/` | Task definitions: requests, tool registries, L4 certificates | Suite statistics, validation tables, appendix examples |
| `outputs/revision_full/<model>/{structural_l4,structural,semantic}_cases.csv` | One row per interaction (7,160 per model): condition, first commitment, termination, residual state | Figures 2 and 3, terminal-state tables, behavioral numbers in the text |
| `outputs/revision_full/protocols.json` | Run settings of every model and suite (derived, see below) | Setup paragraph: reasoning, temperature, output cap, harness limits |
| `outputs/revision_full/ANALYSIS.md`, `analysis/revision_compare.md` | Claims table and model comparison written with the records | Cross-checking text claims |
| `results/revision/*.csv` | Condition summaries, paired contrasts (exact McNemar), decoy exposure, recovery | p-values and contrast counts in the text |
| `outputs/validation/` | L3 and L4 validation reports | Validation and certificate tables |
| `outputs/stage3_records/10_features/<model>/` | Direction quality per layer, layer selection, projections at the selected layer (derived) | Figure 4a, layer and AUC statements |
| `outputs/stage3_records/20_matched/<model>/` | Single-decision and episode summaries, per-episode outcomes | Figure 4b–c, Stage 3 tables and numbers |

Derived files (rules also in `PROVENANCE.json`):
- `outputs/stage3_records/10_features/<model>/directions/projections_layer<L>.csv`: the rows of the full projection
  table (all layers, 43–76 MB) at the selected layer, copied line for line.
- `outputs/revision_full/protocols.json`: every `<model>/<family>_protocol.json`, merged, without provider endpoint hosts.

Not included: trajectories and logs (1.5 GB), Stage 3 activations, directions and replay contexts (7.6 GB), the
submission-era records, code archives and per-run settings that name endpoints or local paths. The figure scripts read
this folder by default; set `AVABENCH_ROOT=../AvaBench-Project` to read the full records instead. Both give identical outputs.
