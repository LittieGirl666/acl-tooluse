# Suite validation reports

These reports certify the task suites behind every behavioral and mechanism run. Both reported **0 failures** on 2026-11-25. Both were rerun with the integrated code on 2026-11-29, again with 0 failures; the L4 rebuild reproduced the five data files byte for byte.

| Report | Command | What it certifies |
|---|---|---|
| `l3_validation/report.json` | `python -m environments.validate_l3` | The 400 L3 tasks: the chain validators (decomposition equivalence, stage necessity, single-step uniqueness), plus exhaustive reachability certificates for 400 tasks × 8 conditions (3,200). Every reachable condition is reachable and every other condition is unreachable. 134 s |
| `l4_validation/report.json` | `python -m environments.build_l4` | The 320 L4 tasks, layers R0–R5 (see below), with 3,200 certificates |

The L4 layers:
- **R0** specification: four steps, a role template, and a dependency named by the request;
- **R1** decomposition and stage necessity;
- **R2** single-step uniqueness;
- **R3** exhaustive chain reachability for every task and condition;
- **R4** request grounding and absence of tool-name leakage;
- **R5** session smoke tests.

`build_l4` also writes the suite files in `data/structural_l4/`, including `certifications.json`. To recheck a suite without overwriting the repository data, run the command with `--data <copy of data/> --report <dir>`.
