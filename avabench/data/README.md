# Tasks and executable resources

`structural/` and `semantic/` contain the fixed `queries.json` and `registry.json` used in the experiments. `structural_l4/` (revision) holds the four-step suite: 64 operations, 8 per domain. Each extends an L3 sibling with a dependency named by the request.

| `structural_l4/` file | Contents |
|---|---|
| `registry.json`, `queries.json` | Suite settings and 320 requests (5 per operation, in the L3 request style) |
| `certifications.json` | Exhaustive reachability certificate for every task × condition (3,200) |
| `experiment_tasks.json`, `pilot_tasks.json` | 192-task subset (3 per operation) and the 50-task pilot set, balanced over domains |

`python -m environments.build_l4` rebuilds and certifies these files. It reproduces them byte for byte; to check without overwriting, pass `--data` with a copy of `data/`. Query records include the user request, canonical arguments, target postcondition, and task identifiers. Registries describe tool signatures, resource schemas, operation chains, and semantic action pairs.

The resource constructors and executable handlers live in [`src/envtoolbench/v2/`](../src/envtoolbench/v2/). Run `python -m environments.build` to export full seed-zero resource rows and example visible inputs. This uses the supplied query wording directly.

`cohorts/qwen3-{8b,4b}.json` stores structural eligibility and the natural-run outcome for each incomplete condition. `cohorts/stage2.json` lists the shared intervention pairs and the subset used for layer sweeps. `cohorts/control_donors.csv` maps each recipient to the paper's matched and random same-condition donors.

These inputs reconstruct the paired replay contexts by executing environment steps; full replay histories and activations are created under `outputs/` when running the experiments.
