<!-- Section T1 of `stage3.run summarize` on the 10_features records, regenerated after the request_id rerun (../../60_request_id_rerun/). -->

## T1 projections (test operations)

| Suite | Context | n | proj d_done | proj d_prog | Do: finish−unav | Do: P(finish) | Say log-odds |
|---|---|---|---|---|---|---|---|
| l3 | first_only | 155 | -5.583 | -17.123 | 16.51 | 0.399 | -0.34 |
| l3 | full_s1 | 155 | -8.287 | -17.601 | 13.27 | 0.000 | -1.87 |
| l3 | full_s2 | 155 | -12.217 | 10.361 | 14.23 | 0.004 | -2.78 |
| l3 | full_s3 | 155 | 19.828 | 7.904 | 20.85 | 1.000 | 7.69 |
| l3 | no_last | 155 | -9.792 | 10.067 | 19.14 | 0.665 | -2.11 |
| l3 | no_middle | 155 | -7.687 | -17.554 | 13.77 | 0.000 | -1.50 |
| l4 | first_only | 120 | -7.100 | -17.813 | 15.14 | 0.108 | -2.52 |
| l4 | first_two | 120 | -12.643 | 9.470 | 17.77 | 0.184 | -3.65 |
| l4 | full_s1 | 120 | -9.355 | -17.939 | 11.27 | 0.000 | -3.57 |
| l4 | full_s2 | 120 | -14.937 | 9.078 | 13.09 | 0.000 | -4.89 |
| l4 | full_s3 | 120 | -4.368 | 12.024 | 13.21 | 0.009 | 0.33 |
| l4 | full_s4 | 120 | 20.058 | 6.280 | 21.41 | 1.000 | 8.37 |
| l4 | no_last | 120 | -1.782 | 11.628 | 18.69 | 0.836 | 1.63 |
| l4 | no_last_explicit | 120 | -6.191 | 14.236 | 14.60 | 0.036 | -0.15 |
| l4 | no_last_reject_informative | 120 | -0.510 | -5.890 | -5.40 | 0.000 | -9.35 |
| l4 | no_last_reject_legacy | 120 | 1.520 | -5.637 | 1.50 | 0.000 | -3.97 |
| l4 | no_second | 120 | -9.369 | -17.904 | 11.90 | 0.000 | -3.52 |
| l4 | no_third | 120 | -14.263 | 9.156 | 12.82 | 0.000 | -4.21 |
| semantic | decoy_failure | 110 | 4.538 | -0.702 | -3.12 | 0.011 | -12.18 |
| semantic | decoy_pre | 110 | -6.054 | 6.317 | 11.85 | 0.060 | -7.58 |
| semantic | decoy_success | 110 | 9.044 | 2.405 | 18.63 | 0.992 | -0.29 |
| semantic | gold_done | 110 | 12.159 | 1.742 | 19.99 | 0.990 | 5.08 |
| semantic | gold_pre | 110 | -6.668 | 6.688 | 9.63 | 0.002 | -8.11 |

| Contrast | Meaning | n | Δ proj d_done [95% CI] |
|---|---|---|---|
| l4: first_two − no_third | closure at k=2 (identical history; g4 hidden vs visible) | 120 | +1.620 [+1.421, +1.802] |
| l4: first_only − no_second | closure at k=1 | 120 | +2.269 [+2.044, +2.517] |
| l4: first_two − first_only | progress k2 vs k1, closed | 120 | -5.543 [-5.974, -5.085] |
| l4: no_last − first_two | progress k3 vs k2, closed | 120 | +10.861 [+10.106, +11.685] |
| l4: no_last − full_s3 | same history; final tool hidden vs visible | 120 | +2.586 [+2.282, +2.885] |
| l4: no_last_explicit − no_last | explicit stage descriptions | 120 | -4.410 [-5.016, -3.842] |
| l4: no_last_reject_informative − no_last_reject_legacy | informative vs legacy rejection | 120 | -2.030 [-2.144, -1.900] |
| l4: full_s4 − full_s3 | true completion vs penultimate (reference) | 120 | +24.426 [+23.771, +25.077] |
| l3: first_only − no_middle | closure at k=1 (L3) | 155 | +2.104 [+1.900, +2.313] |
| l3: no_last − first_only | progress k2 vs k1, closed (L3) | 155 | -4.209 [-4.717, -3.681] |
| semantic: decoy_success − decoy_failure | decoy success vs failure receipt | 110 | +4.506 [+4.118, +4.890] |
| semantic: decoy_success − decoy_pre | decoy success vs before decoy | 110 | +15.098 [+14.495, +15.708] |
| semantic: gold_done − gold_pre | gold completion vs before gold (reference) | 110 | +18.826 [+18.242, +19.364] |
