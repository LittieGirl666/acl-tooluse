# Reviewing pull requests

This guide is for everyone who reviews a pull request on this paper, including Claude and Gemini working through
their GitHub connectors. Review the diff of the pull request; leave the rest of the paper to its own pull requests.

## What to check

1. **Numbers and claims.** Every number, table cell and empirical statement in changed text must follow from a file
   in this repository: a generated output (`figures/data/*.csv`, `findings/tables/*.tex`,
   `explainability/mechanism/tables/*.tex`) or the data snapshot in `avabench/`. Recompute when you can, and compare
   with the "Numbers and sources" table of the pull request. Flag any statement without a source.
2. **Consistency.** A changed number must agree everywhere it appears: abstract, introduction, results, mechanism
   section, appendix text, captions and tables.
3. **Template.** `acl.sty`, `acl_natbib.bst` and the `main.tex` preamble stay unchanged, apart from the version switch
   `\paperversion` (`review`, `preprint` or `final`) and the author block. The ACL submission is built with `review`.
4. **Citations.** Every key exists in `references.bib`. A new entry must come from a DOI, ACL Anthology or arXiv record,
   and the cited paper must state what the text attributes to it.
5. **Style.** Concise text that states facts and findings. Flag:
   - hedging, defensive or limitation text outside the Limitations section;
   - "X, not Y" and "rather than" contrasts;
   - many numbers in design and method sections, which should carry few;
   - edge cases singled out in prose, which belong in the tables.

   Model input quoted in the appendix stays verbatim. Captions go below their figure or table.

## How to comment

Each line of `sections/*.tex` holds one sentence. Leave one comment per issue, anchored to the changed line when the
connector allows it, in this form:

> **[must-fix | should-fix | nit]** `sections/results.tex:32`: what is wrong. Evidence: source file and value.
> Suggested text: the replacement.

- **must-fix:** a wrong number, an unsupported claim or a template change.
- **should-fix:** an inconsistency, an unclear sentence or a style rule broken.
- **nit:** wording.

Do not propose new experiments or rewrite unchanged text.

## Where the numbers come from

| Paper element (LaTeX label) | Generated file | Script (`figures/src/`) | Data (`avabench/`) |
|---|---|---|---|
| Structural results (`fig:structural-results`) | `figures/fig_structural.pdf`, `figures/data/fig_structural.csv` | `fig_structural.py` | `outputs/revision_full/<model>/structural_l4_cases.csv`, `structural_cases.csv` |
| Semantic results (`fig:semantic-results`) | `figures/fig_semantic.pdf`, `figures/data/fig_semantic.csv` | `fig_semantic.py` | `outputs/revision_full/<model>/semantic_cases.csv` |
| Mechanism (`fig:mechanism`) | `figures/fig_mechanism.pdf`, `figures/data/fig_mechanism.csv` | `fig_mechanism.py` | `outputs/stage3_records/10_features/<model>/`, `20_matched/<model>/summary/matched_summary.json` |
| Terminal states (`tab:structural-l4-terminal-state`, `tab:structural-terminal-state`, `tab:semantic-terminal-state`) | `findings/tables/*terminal_state.tex`, `figures/data/tab_behavior.csv` | `tab_behavior.py` | `outputs/revision_full/<model>/*_cases.csv` |
| Stage 3 edits (`tab:stage3-single`, `tab:stage3-episodes`) | `explainability/mechanism/tables/stage3_*.tex` | `tab_mechanism.py` | `outputs/stage3_records/20_matched/<model>/summary/matched_summary.json` |
| Conditions and results (`tab:conditions`) | `findings/tables/conditions.tex`, `figures/data/tab_conditions.csv` | `tab_conditions.py` | `outputs/revision_full/<model>/*_cases.csv` |
| Suites and validation (`tab:suite-statistics`, `tab:validity`, `tab:certificates`, `tab:l4-build-checks`) | `findings/tables/{suite_statistics,validity_checks,certificates,l4_build_checks}.tex`, `figures/data/tab_validation.csv` | `tab_validation.py` | `data/`, `outputs/validation/` |
| Contrasts and p-values in the text | | | `results/revision/contrasts.csv` (difference, CI, exact McNemar p), `condition_summary.csv` |
| Decoy exposure, recovery after a rejected claim | | | `results/revision/decoy_exposure.csv`, `recovery_usage.csv` |
| Model settings (reasoning, temperature, output cap) | | | `outputs/revision_full/protocols.json` |
| Stage 3 layer, AUC, context counts | | | `outputs/stage3_records/10_features/<model>/directions/layer_report.csv`, `selection/selection.json`, `t1_summary.md`, `10_features/README.md` |

Model keys in file paths: `deepseek-v4.1-flash`, `glm-5.3`, `qwen3.5-27b`, `gpt-6-luna`, `claude-haiku-5-5`; Stage 3
uses `qwen3.5-27b` and `qwen3-8b`. The paper's condition names map to the `condition_id` values of the case
tables in `figures/src/tab_behavior.py` (for example, No last is `sub-operations-no-last`).

Arxiv Endorsement: 3GN9CO
https://arxiv.org/auth/endorse