# AvaBench paper: paper-only snapshot

This branch holds only the LaTeX sources of the paper and the figures and tables it includes, taken from `main` at 4d02bc5. It compiles on its own (ACL template, review mode).

| Path | Contents |
|---|---|
| `main.tex`, `acl.sty`, `acl_natbib.bst` | ACL template and document skeleton |
| `sections/` | Paper text, one sentence per line: abstract, introduction, related work, benchmark, results, mechanisms, discussion, conclusion, limitations, appendices |
| `references.bib` | Bibliography |
| `figures/*.pdf` | Figures 1-4 |
| `findings/tables/`, `explainability/mechanism/tables/` | Tables input by the appendices |

Data, analysis scripts, figure sources and plotted numbers live on `main`. This branch is rebuilt from `main` when the paper changes; edit on `main`, and do not merge this branch into `main`.
