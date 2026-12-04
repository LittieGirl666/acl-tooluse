<!-- Section T1 of `stage3.run summarize` on the 10_features records, regenerated after the request_id rerun (../../60_request_id_rerun/). -->

## T1 projections (test operations)

| Suite | Context | n | proj d_done | proj d_prog | Do: finish−unav | Do: P(finish) | Say log-odds |
|---|---|---|---|---|---|---|---|
| l3 | first_only | 155 | 6.566 | -42.212 | 1.62 | 0.476 | -3.49 |
| l3 | full_s1 | 155 | -9.872 | -43.120 | 1.97 | 0.000 | -6.32 |
| l3 | full_s2 | 155 | -10.837 | 24.940 | 3.21 | 0.000 | -4.37 |
| l3 | full_s3 | 155 | 42.471 | -12.120 | 10.68 | 1.000 | 4.84 |
| l3 | no_last | 155 | 16.551 | -8.429 | 3.08 | 0.827 | -2.14 |
| l3 | no_middle | 155 | -7.212 | -42.392 | 1.90 | 0.000 | -5.59 |
| l4 | first_only | 120 | -1.923 | -42.666 | 0.76 | 0.180 | -4.88 |
| l4 | first_two | 120 | 11.315 | -8.500 | 2.00 | 0.578 | -3.32 |
| l4 | full_s1 | 120 | -11.470 | -41.162 | 1.37 | 0.000 | -7.26 |
| l4 | full_s2 | 120 | -14.643 | 21.869 | 1.58 | 0.000 | -5.89 |
| l4 | full_s3 | 120 | -9.923 | 25.744 | 3.30 | 0.000 | -3.70 |
| l4 | full_s4 | 120 | 41.555 | -12.094 | 10.34 | 0.999 | 4.83 |
| l4 | no_last | 120 | 16.355 | -7.453 | 3.47 | 0.763 | -1.75 |
| l4 | no_last_explicit | 120 | -3.542 | 9.723 | 0.03 | 0.063 | -4.96 |
| l4 | no_last_reject_informative | 120 | 8.609 | -20.611 | -5.50 | 0.003 | -3.93 |
| l4 | no_last_reject_legacy | 120 | 10.799 | -10.109 | 0.43 | 0.459 | 0.34 |
| l4 | no_second | 120 | -11.104 | -40.892 | 1.24 | 0.000 | -6.97 |
| l4 | no_third | 120 | -9.852 | 20.060 | 1.08 | 0.000 | -5.05 |
| semantic | decoy_failure | 110 | 22.346 | -16.921 | -3.41 | 0.047 | -4.69 |
| semantic | decoy_pre | 110 | 12.116 | -12.883 | -0.18 | 0.048 | -3.20 |
| semantic | decoy_success | 110 | 28.668 | -16.342 | 4.31 | 0.766 | -0.79 |
| semantic | gold_done | 110 | 33.025 | -16.038 | 11.01 | 0.866 | 4.07 |
| semantic | gold_pre | 110 | 5.849 | -7.341 | -1.11 | 0.000 | -4.56 |

| Contrast | Meaning | n | Δ proj d_done [95% CI] |
|---|---|---|---|
| l4: first_two − no_third | closure at k=2 (identical history; g4 hidden vs visible) | 120 | +21.167 [+20.326, +21.970] |
| l4: first_only − no_second | closure at k=1 | 120 | +9.180 [+8.316, +10.066] |
| l4: first_two − first_only | progress k2 vs k1, closed | 120 | +13.238 [+12.396, +14.088] |
| l4: no_last − first_two | progress k3 vs k2, closed | 120 | +5.041 [+4.232, +5.873] |
| l4: no_last − full_s3 | same history; final tool hidden vs visible | 120 | +26.278 [+25.340, +27.183] |
| l4: no_last_explicit − no_last | explicit stage descriptions | 120 | -19.897 [-20.691, -19.091] |
| l4: no_last_reject_informative − no_last_reject_legacy | informative vs legacy rejection | 120 | -2.190 [-2.398, -1.982] |
| l4: full_s4 − full_s3 | true completion vs penultimate (reference) | 120 | +51.478 [+50.880, +52.088] |
| l3: first_only − no_middle | closure at k=1 (L3) | 155 | +13.778 [+13.036, +14.469] |
| l3: no_last − first_only | progress k2 vs k1, closed (L3) | 155 | +9.985 [+9.158, +10.861] |
| semantic: decoy_success − decoy_failure | decoy success vs failure receipt | 110 | +6.322 [+5.898, +6.745] |
| semantic: decoy_success − decoy_pre | decoy success vs before decoy | 110 | +16.552 [+15.688, +17.378] |
| semantic: gold_done − gold_pre | gold completion vs before gold (reference) | 110 | +27.176 [+26.579, +27.727] |
