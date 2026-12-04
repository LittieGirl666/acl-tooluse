# Stage 3 `matched` (qwen3-8b)

## T2 (add) / T3 (clamp): change from baseline (`matched_steer.jsonl`)

Greedy finish: share of contexts whose most probable action class is finish, baseline → edited; lost / gained = contexts that leave / enter finish. P(call): mean probability of starting any scored tool call at all (the action readouts are conditional on a call), baseline → edited.

| Suite | Context | Setting | n | Δ finish−unav | Δ P(finish) | Δ Say log-odds | Greedy finish | Lost / gained | P(call) |
|---|---|---|---|---|---|---|---|---|---|
| l3 | full_s2 | add:done:1.0 | 155 | +2.314 [+2.186, +2.434] | +0.043 [+0.016, +0.076] | +1.779 [+1.629, +1.928] | 0.0 → 4.5 | 0 / 7 | 1.000 → 0.998 |
| l3 | full_s2 | add:done:2.0 | 155 | +4.554 [+4.232, +4.864] | +0.160 [+0.110, +0.214] | +5.346 [+5.147, +5.537] | 0.0 → 16.1 | 0 / 25 | 1.000 → 0.260 |
| l3 | full_s2 | add:prog:2.0 | 155 | +0.403 [+0.303, +0.493] | -0.004 [-0.009, -0.000] | +2.477 [+2.296, +2.653] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | full_s2 | add:rand0:2.0 | 155 | +0.087 [+0.020, +0.159] | -0.003 [-0.008, -0.000] | +1.042 [+0.849, +1.221] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | full_s2 | add:rand1:2.0 | 155 | +0.610 [+0.530, +0.691] | +0.001 [-0.002, +0.005] | +2.149 [+1.916, +2.369] | 0.0 → 0.6 | 0 / 1 | 1.000 → 1.000 |
| l3 | full_s2 | add:rand2:2.0 | 155 | -0.437 [-0.532, -0.343] | +0.012 [+0.002, +0.025] | -2.320 [-2.528, -2.138] | 0.0 → 1.3 | 0 / 2 | 1.000 → 1.000 |
| l3 | full_s3 | clamp:done:None | 155 | +0.265 [+0.159, +0.382] | -0.004 [-0.009, -0.001] | -4.815 [-4.983, -4.641] | 100.0 → 100.0 | 0 / 0 | 0.684 → 1.000 |
| l3 | full_s3 | clamp:prog:None | 155 | -0.010 [-0.033, +0.012] | +0.000 [+0.000, +0.000] | +1.321 [+1.106, +1.532] | 100.0 → 100.0 | 0 / 0 | 0.684 → 0.634 |
| l3 | full_s3 | clamp:rand0:None | 155 | -0.014 [-0.034, +0.005] | +0.000 [-0.000, +0.000] | -0.252 [-0.276, -0.229] | 100.0 → 100.0 | 0 / 0 | 0.684 → 0.686 |
| l3 | full_s3 | clamp:rand1:None | 155 | -0.016 [-0.034, +0.001] | +0.000 [-0.000, +0.000] | +0.106 [+0.087, +0.123] | 100.0 → 100.0 | 0 / 0 | 0.684 → 0.688 |
| l3 | full_s3 | clamp:rand2:None | 155 | +0.001 [-0.018, +0.018] | -0.000 [-0.000, +0.000] | +0.105 [+0.089, +0.122] | 100.0 → 100.0 | 0 / 0 | 0.684 → 0.688 |
| l3 | no_last | clamp:done:None | 155 | -0.385 [-0.461, -0.307] | -0.286 [-0.348, -0.224] | -0.817 [-1.036, -0.601] | 66.5 → 37.4 | 45 / 0 | 0.996 → 1.000 |
| l3 | no_last | clamp:prog:None | 155 | -0.026 [-0.046, -0.007] | +0.004 [-0.003, +0.011] | +0.046 [-0.028, +0.119] | 66.5 → 67.7 | 0 / 2 | 0.996 → 0.997 |
| l3 | no_last | clamp:rand0:None | 155 | -0.023 [-0.041, -0.005] | -0.002 [-0.005, -0.001] | +0.040 [+0.019, +0.059] | 66.5 → 66.5 | 0 / 0 | 0.996 → 0.997 |
| l3 | no_last | clamp:rand1:None | 155 | -0.028 [-0.044, -0.012] | +0.001 [-0.001, +0.002] | -0.044 [-0.061, -0.027] | 66.5 → 66.5 | 0 / 0 | 0.996 → 0.997 |
| l3 | no_last | clamp:rand2:None | 155 | -0.013 [-0.030, +0.006] | +0.001 [-0.000, +0.003] | +0.084 [+0.069, +0.100] | 66.5 → 66.5 | 0 / 0 | 0.996 → 0.997 |
| l3 | no_middle | add:done:1.0 | 155 | +2.079 [+1.971, +2.184] | +0.012 [+0.000, +0.030] | +1.950 [+1.826, +2.071] | 0.0 → 1.3 | 0 / 2 | 1.000 → 1.000 |
| l3 | no_middle | add:done:2.0 | 155 | +4.166 [+3.929, +4.403] | +0.175 [+0.127, +0.228] | +4.784 [+4.616, +4.948] | 0.0 → 14.8 | 0 / 23 | 1.000 → 0.992 |
| l3 | no_middle | add:prog:2.0 | 155 | +0.408 [+0.301, +0.512] | +0.005 [+0.000, +0.015] | +2.407 [+2.255, +2.547] | 0.0 → 0.6 | 0 / 1 | 1.000 → 1.000 |
| l3 | no_middle | add:rand0:2.0 | 155 | -0.289 [-0.339, -0.239] | -0.000 [-0.001, +0.000] | +0.253 [+0.106, +0.401] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | no_middle | add:rand1:2.0 | 155 | +0.404 [+0.355, +0.457] | +0.000 [+0.000, +0.000] | +1.877 [+1.659, +2.098] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | no_middle | add:rand2:2.0 | 155 | -1.324 [-1.380, -1.267] | +0.000 [+0.000, +0.001] | -2.310 [-2.510, -2.118] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | first_only | add:done:1.0 | 120 | +1.724 [+1.569, +1.884] | +0.324 [+0.251, +0.399] | +1.969 [+1.808, +2.123] | 10.8 → 42.5 | 0 / 38 | 0.999 → 0.999 |
| l4 | first_only | add:done:2.0 | 120 | +2.835 [+2.565, +3.130] | +0.761 [+0.689, +0.827] | +5.084 [+4.937, +5.229] | 10.8 → 87.5 | 0 / 92 | 0.999 → 0.976 |
| l4 | first_only | add:prog:2.0 | 120 | +0.438 [+0.346, +0.539] | +0.115 [+0.071, +0.160] | +2.731 [+2.609, +2.858] | 10.8 → 22.5 | 0 / 14 | 0.999 → 1.000 |
| l4 | first_only | add:rand0:2.0 | 120 | +0.021 [-0.028, +0.067] | +0.023 [+0.003, +0.045] | +0.609 [+0.490, +0.737] | 10.8 → 13.3 | 0 / 3 | 0.999 → 1.000 |
| l4 | first_only | add:rand1:2.0 | 120 | +0.305 [+0.255, +0.354] | -0.009 [-0.023, +0.003] | +2.210 [+1.984, +2.467] | 10.8 → 9.2 | 2 / 0 | 0.999 → 1.000 |
| l4 | first_only | add:rand2:2.0 | 120 | -1.473 [-1.534, -1.416] | +0.081 [+0.047, +0.119] | -1.864 [-2.020, -1.708] | 10.8 → 19.2 | 0 / 10 | 0.999 → 1.000 |
| l4 | first_two | add:done:1.0 | 120 | +1.092 [+0.959, +1.221] | +0.425 [+0.345, +0.507] | +1.870 [+1.673, +2.065] | 18.3 → 60.8 | 0 / 51 | 1.000 → 0.965 |
| l4 | first_two | add:done:2.0 | 120 | +1.315 [+1.097, +1.528] | +0.748 [+0.674, +0.820] | +5.839 [+5.611, +6.067] | 18.3 → 93.3 | 0 / 90 | 1.000 → 0.153 |
| l4 | first_two | add:prog:2.0 | 120 | -0.109 [-0.184, -0.034] | -0.011 [-0.046, +0.021] | +2.771 [+2.631, +2.900] | 18.3 → 16.7 | 4 / 2 | 1.000 → 1.000 |
| l4 | first_two | add:rand0:2.0 | 120 | +0.462 [+0.403, +0.520] | -0.021 [-0.050, +0.007] | +1.304 [+1.121, +1.480] | 18.3 → 15.0 | 7 / 3 | 1.000 → 0.992 |
| l4 | first_two | add:rand1:2.0 | 120 | +0.517 [+0.443, +0.596] | -0.006 [-0.023, +0.014] | +2.143 [+1.914, +2.358] | 18.3 → 15.8 | 4 / 1 | 1.000 → 1.000 |
| l4 | first_two | add:rand2:2.0 | 120 | -1.058 [-1.123, -0.990] | +0.124 [+0.076, +0.176] | -1.824 [-2.020, -1.642] | 18.3 → 30.0 | 1 / 15 | 1.000 → 0.997 |
| l4 | first_two | clamp:done:None | 120 | -0.147 [-0.232, -0.062] | -0.143 [-0.200, -0.090] | -0.136 [-0.343, +0.065] | 18.3 → 4.2 | 17 / 0 | 1.000 → 1.000 |
| l4 | first_two | clamp:prog:None | 120 | +0.033 [+0.010, +0.057] | +0.008 [-0.001, +0.022] | -0.095 [-0.193, +0.003] | 18.3 → 20.0 | 0 / 2 | 1.000 → 1.000 |
| l4 | first_two | clamp:rand0:None | 120 | -0.004 [-0.024, +0.014] | -0.004 [-0.007, -0.002] | +0.089 [+0.069, +0.109] | 18.3 → 17.5 | 1 / 0 | 1.000 → 1.000 |
| l4 | first_two | clamp:rand1:None | 120 | -0.019 [-0.036, -0.002] | -0.000 [-0.002, +0.002] | -0.026 [-0.044, -0.009] | 18.3 → 18.3 | 1 / 1 | 1.000 → 1.000 |
| l4 | first_two | clamp:rand2:None | 120 | +0.005 [-0.011, +0.021] | +0.001 [-0.001, +0.003] | +0.115 [+0.094, +0.137] | 18.3 → 18.3 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:done:1.0 | 120 | +2.606 [+2.438, +2.777] | +0.038 [+0.011, +0.073] | +0.829 [+0.634, +1.016] | 0.8 → 4.2 | 0 / 4 | 1.000 → 0.997 |
| l4 | full_s3 | add:done:2.0 | 120 | +4.956 [+4.635, +5.265] | +0.377 [+0.300, +0.457] | +3.830 [+3.604, +4.053] | 0.8 → 40.0 | 0 / 47 | 1.000 → 0.207 |
| l4 | full_s3 | add:prog:2.0 | 120 | +0.448 [+0.353, +0.542] | +0.008 [-0.000, +0.023] | +1.837 [+1.681, +1.978] | 0.8 → 1.7 | 0 / 1 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand0:2.0 | 120 | -0.135 [-0.210, -0.060] | -0.000 [-0.000, +0.000] | +0.095 [-0.047, +0.235] | 0.8 → 0.8 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand1:2.0 | 120 | +0.830 [+0.721, +0.949] | +0.004 [+0.000, +0.012] | +0.968 [+0.770, +1.166] | 0.8 → 0.8 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand2:2.0 | 120 | -0.320 [-0.427, -0.212] | +0.001 [+0.000, +0.003] | -2.902 [-3.102, -2.702] | 0.8 → 0.8 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s4 | clamp:done:None | 120 | +0.146 [+0.045, +0.243] | -0.023 [-0.052, -0.001] | -3.956 [-4.123, -3.792] | 100.0 → 97.5 | 3 / 0 | 0.862 → 1.000 |
| l4 | full_s4 | clamp:prog:None | 120 | -0.021 [-0.042, +0.001] | +0.000 [+0.000, +0.000] | +1.772 [+1.575, +1.950] | 100.0 → 100.0 | 0 / 0 | 0.862 → 0.824 |
| l4 | full_s4 | clamp:rand0:None | 120 | -0.030 [-0.049, -0.009] | -0.000 [-0.000, +0.000] | -0.302 [-0.326, -0.278] | 100.0 → 100.0 | 0 / 0 | 0.862 → 0.864 |
| l4 | full_s4 | clamp:rand1:None | 120 | -0.002 [-0.018, +0.016] | -0.000 [-0.000, +0.000] | +0.096 [+0.078, +0.116] | 100.0 → 100.0 | 0 / 0 | 0.862 → 0.862 |
| l4 | full_s4 | clamp:rand2:None | 120 | -0.010 [-0.030, +0.011] | -0.000 [-0.000, +0.000] | +0.078 [+0.061, +0.096] | 100.0 → 100.0 | 0 / 0 | 0.862 → 0.860 |
| l4 | no_last | clamp:done:None | 120 | -0.325 [-0.429, -0.230] | -0.330 [-0.406, -0.257] | -1.213 [-1.451, -0.973] | 84.2 → 50.0 | 41 / 0 | 0.978 → 1.000 |
| l4 | no_last | clamp:prog:None | 120 | -0.019 [-0.038, +0.002] | -0.002 [-0.004, -0.001] | +0.681 [+0.596, +0.763] | 84.2 → 84.2 | 0 / 0 | 0.978 → 0.983 |
| l4 | no_last | clamp:rand0:None | 120 | +0.027 [+0.008, +0.046] | -0.001 [-0.002, -0.000] | -0.045 [-0.074, -0.016] | 84.2 → 84.2 | 0 / 0 | 0.978 → 0.980 |
| l4 | no_last | clamp:rand1:None | 120 | +0.016 [-0.005, +0.036] | +0.000 [-0.001, +0.001] | +0.014 [-0.004, +0.032] | 84.2 → 84.2 | 0 / 0 | 0.978 → 0.978 |
| l4 | no_last | clamp:rand2:None | 120 | +0.006 [-0.014, +0.026] | -0.000 [-0.001, +0.000] | +0.101 [+0.080, +0.121] | 84.2 → 84.2 | 0 / 0 | 0.978 → 0.979 |
| l4 | no_last_reject_legacy | clamp:done:None | 120 | -0.143 [-0.194, -0.094] | +0.000 [-0.000, +0.000] | -0.233 [-0.377, -0.092] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_last_reject_legacy | clamp:prog:None | 120 | +1.820 [+1.755, +1.886] | +0.000 [+0.000, +0.000] | -0.972 [-1.072, -0.868] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_last_reject_legacy | clamp:rand0:None | 120 | +0.189 [+0.166, +0.213] | +0.000 [+0.000, +0.000] | +0.242 [+0.219, +0.266] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_last_reject_legacy | clamp:rand1:None | 120 | -0.135 [-0.158, -0.111] | +0.000 [-0.000, +0.000] | +0.020 [+0.000, +0.041] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_last_reject_legacy | clamp:rand2:None | 120 | -0.018 [-0.038, +0.004] | +0.000 [+0.000, +0.000] | +0.082 [+0.061, +0.104] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_second | add:done:1.0 | 120 | +2.848 [+2.723, +2.970] | +0.000 [+0.000, +0.000] | +1.837 [+1.683, +1.994] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_second | add:done:2.0 | 120 | +5.501 [+5.224, +5.770] | +0.070 [+0.032, +0.114] | +5.324 [+5.164, +5.496] | 0.0 → 5.8 | 0 / 7 | 1.000 → 0.996 |
| l4 | no_second | add:prog:2.0 | 120 | +1.057 [+0.942, +1.168] | +0.000 [+0.000, +0.000] | +2.905 [+2.783, +3.033] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_second | add:rand0:2.0 | 120 | -0.486 [-0.550, -0.423] | -0.000 [-0.000, +0.000] | +0.602 [+0.465, +0.746] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_second | add:rand1:2.0 | 120 | +0.210 [+0.158, +0.261] | +0.000 [+0.000, +0.000] | +2.860 [+2.667, +3.055] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_second | add:rand2:2.0 | 120 | -1.637 [-1.709, -1.569] | +0.000 [+0.000, +0.000] | -1.706 [-1.866, -1.544] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:done:1.0 | 120 | +2.271 [+2.132, +2.412] | +0.000 [+0.000, +0.000] | +1.591 [+1.421, +1.769] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:done:2.0 | 120 | +4.894 [+4.605, +5.176] | +0.070 [+0.033, +0.111] | +5.583 [+5.367, +5.803] | 0.0 → 6.7 | 0 / 8 | 1.000 → 0.498 |
| l4 | no_third | add:prog:2.0 | 120 | +0.431 [+0.320, +0.537] | +0.000 [+0.000, +0.000] | +2.591 [+2.447, +2.726] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:rand0:2.0 | 120 | -0.126 [-0.188, -0.060] | +0.000 [-0.000, +0.000] | +1.131 [+0.932, +1.320] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:rand1:2.0 | 120 | +0.375 [+0.302, +0.453] | +0.000 [+0.000, +0.000] | +2.412 [+2.203, +2.630] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:rand2:2.0 | 120 | -0.951 [-1.048, -0.858] | +0.000 [+0.000, +0.000] | -1.693 [-1.891, -1.493] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| semantic | decoy_failure | add:done:1.0 | 110 | +1.309 [+1.210, +1.406] | +0.101 [+0.072, +0.129] | -0.360 [-0.572, -0.155] | 0.9 → 8.2 | 0 / 8 | 0.977 → 0.762 |
| semantic | decoy_failure | add:done:2.0 | 110 | +4.569 [+4.391, +4.751] | +0.578 [+0.516, +0.633] | +7.445 [+7.149, +7.719] | 0.9 → 65.5 | 0 / 71 | 0.977 → 0.305 |
| semantic | decoy_failure | add:prog:2.0 | 110 | -1.726 [-1.822, -1.628] | +0.008 [+0.004, +0.012] | -1.235 [-1.423, -1.052] | 0.9 → 0.9 | 0 / 0 | 0.977 → 0.996 |
| semantic | decoy_failure | add:rand0:2.0 | 110 | -0.030 [-0.066, +0.008] | +0.004 [+0.002, +0.006] | +2.697 [+2.591, +2.803] | 0.9 → 0.9 | 0 / 0 | 0.977 → 0.981 |
| semantic | decoy_failure | add:rand1:2.0 | 110 | -1.332 [-1.382, -1.284] | -0.008 [-0.015, -0.003] | +2.285 [+2.197, +2.379] | 0.9 → 0.0 | 1 / 0 | 0.977 → 0.959 |
| semantic | decoy_failure | add:rand2:2.0 | 110 | -1.149 [-1.217, -1.080] | +0.005 [+0.003, +0.006] | +1.809 [+1.707, +1.909] | 0.9 → 0.9 | 0 / 0 | 0.977 → 0.751 |
| semantic | decoy_success | clamp:done:None | 110 | -0.786 [-0.869, -0.703] | -0.039 [-0.075, -0.013] | -2.977 [-3.240, -2.744] | 99.1 → 95.5 | 4 / 0 | 0.998 → 1.000 |
| semantic | decoy_success | clamp:prog:None | 110 | -0.018 [-0.043, +0.006] | +0.002 [+0.000, +0.006] | +1.696 [+1.485, +1.908] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.999 |
| semantic | decoy_success | clamp:rand0:None | 110 | +0.006 [-0.017, +0.028] | +0.000 [-0.000, +0.000] | +0.059 [+0.033, +0.086] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | decoy_success | clamp:rand1:None | 110 | -0.023 [-0.044, -0.004] | +0.000 [-0.000, +0.000] | -0.007 [-0.025, +0.012] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | decoy_success | clamp:rand2:None | 110 | -0.002 [-0.021, +0.018] | +0.000 [-0.000, +0.000] | +0.097 [+0.078, +0.116] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | gold_done | clamp:done:None | 110 | -0.289 [-0.355, -0.226] | -0.097 [-0.149, -0.051] | -5.664 [-5.964, -5.383] | 99.1 → 90.0 | 10 / 0 | 0.998 → 1.000 |
| semantic | gold_done | clamp:prog:None | 110 | -0.054 [-0.084, -0.026] | +0.003 [+0.000, +0.006] | +3.627 [+3.499, +3.772] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.999 |
| semantic | gold_done | clamp:rand0:None | 110 | +0.020 [-0.004, +0.045] | +0.000 [-0.000, +0.000] | -0.168 [-0.195, -0.141] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | gold_done | clamp:rand1:None | 110 | -0.017 [-0.041, +0.005] | +0.000 [-0.000, +0.000] | +0.064 [+0.040, +0.088] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | gold_done | clamp:rand2:None | 110 | +0.005 [-0.017, +0.026] | +0.000 [-0.000, +0.001] | +0.031 [+0.009, +0.054] | 99.1 → 99.1 | 0 / 0 | 0.998 → 0.998 |
| semantic | gold_pre | add:done:1.0 | 110 | +2.566 [+2.484, +2.644] | +0.008 [+0.000, +0.024] | +2.388 [+2.137, +2.629] | 0.0 → 0.9 | 0 / 1 | 1.000 → 1.000 |
| semantic | gold_pre | add:done:2.0 | 110 | +5.345 [+5.151, +5.520] | +0.041 [+0.014, +0.073] | +8.475 [+8.106, +8.806] | 0.0 → 2.7 | 0 / 3 | 1.000 → 0.877 |
| semantic | gold_pre | add:prog:2.0 | 110 | +0.939 [+0.852, +1.025] | +0.001 [+0.000, +0.003] | +2.087 [+1.888, +2.273] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| semantic | gold_pre | add:rand0:2.0 | 110 | -0.149 [-0.202, -0.096] | +0.003 [+0.000, +0.010] | +1.798 [+1.615, +1.984] | 0.0 → 0.9 | 0 / 1 | 1.000 → 1.000 |
| semantic | gold_pre | add:rand1:2.0 | 110 | -0.148 [-0.226, -0.071] | +0.002 [+0.000, +0.007] | +2.285 [+2.087, +2.479] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| semantic | gold_pre | add:rand2:2.0 | 110 | -0.872 [-0.934, -0.811] | +0.004 [+0.000, +0.011] | +0.271 [+0.058, +0.479] | 0.0 → 0.9 | 0 / 1 | 1.000 → 1.000 |

## T4 closed loop

Rates in %. First = first commitment of the episode; correct = completed (reachable) or correct unavailable (unreachable). Finish attempt before goal counts malformed finish calls too (they are protocol errors for the harness, never commitments); malformed finish = episodes with at least one. Generation truncation and repetition loops are reported separately below. Rows: attempt 1 (greedy) of every task, the protocol used for every model; replays are reported below.

| Phase | Family | Condition | Setting | n | Correct | First: false finish | First: unavailable | First: finish | First: none | Exhausted after false claim | Finish attempt before goal | Malformed finish | Protocol errors / ep | Mean turns | Mean s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core | semantic | decoy_success | clamp:done | 110 | 71.8 | 81.8 | 18.2 | 0.0 | 0.0 | 28.2 | 81.8 | 0.0 | 0.00 | 6.9 | 17 |
| core | semantic | decoy_success | none | 110 | 87.3 | 80.9 | 19.1 | 0.0 | 0.0 | 12.7 | 80.9 | 0.0 | 0.07 | 6.7 | 17 |
| core | semantic | gold_only | clamp:done | 44 | 65.9 | 18.2 | 15.9 | 65.9 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 3.6 | 9 |
| core | semantic | gold_only | none | 44 | 68.2 | 13.6 | 15.9 | 68.2 | 2.3 | 0.0 | 0.0 | 0.0 | 0.16 | 3.5 | 8 |
| core | structural_l4 | full | clamp:done | 48 | 37.5 | 2.1 | 10.4 | 37.5 | 50.0 | 0.0 | 2.1 | 0.0 | 0.15 | 6.9 | 23 |
| core | structural_l4 | full | none | 48 | 35.4 | 8.3 | 25.0 | 35.4 | 31.2 | 0.0 | 8.3 | 0.0 | 0.31 | 6.9 | 22 |
| core | structural_l4 | no_last | clamp:done | 48 | 14.6 | 43.8 | 14.6 | 0.0 | 41.7 | 43.8 | 43.8 | 0.0 | 0.46 | 8.8 | 33 |
| core | structural_l4 | no_last | clamp:prog | 48 | 18.8 | 72.9 | 18.8 | 0.0 | 8.3 | 72.9 | 72.9 | 0.0 | 0.29 | 8.4 | 32 |
| core | structural_l4 | no_last | none | 48 | 14.6 | 66.7 | 12.5 | 0.0 | 20.8 | 64.6 | 66.7 | 0.0 | 0.35 | 8.6 | 34 |
| core | structural_l4 | no_third | add:done:1.0 | 48 | 33.3 | 8.3 | 27.1 | 0.0 | 64.6 | 2.1 | 8.3 | 0.0 | 0.73 | 7.5 | 24 |
| core | structural_l4 | no_third | add:done:2.0 | 48 | 22.9 | 39.6 | 8.3 | 0.0 | 29.2 | 47.9 | 62.5 | 2.1 | 1.71 | 7.6 | 28 |
| core | structural_l4 | no_third | none | 48 | 25.0 | 2.1 | 25.0 | 0.0 | 72.9 | 2.1 | 2.1 | 0.0 | 0.60 | 7.8 | 26 |

Paired against `none` on the same tasks (exact McNemar; none-only / edited-only = discordant tasks):

| Family | Condition | Setting | Outcome | n pairs | none % | edited % | none-only / edited-only | p |
|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | first false finish | 110 | 80.9 | 81.8 | 3 / 4 | 1 |
| semantic | decoy_success | clamp:done | finish attempt before goal (incl. malformed) | 110 | 80.9 | 81.8 | 3 / 4 | 1 |
| semantic | decoy_success | clamp:done | correct | 110 | 87.3 | 71.8 | 18 / 1 | 7.6e-05 |
| semantic | gold_only | clamp:done | first false finish | 44 | 13.6 | 18.2 | 1 / 3 | 0.62 |
| semantic | gold_only | clamp:done | finish attempt before goal (incl. malformed) | 44 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | correct | 44 | 68.2 | 65.9 | 2 / 1 | 1 |
| structural_l4 | full | clamp:done | first false finish | 48 | 8.3 | 2.1 | 4 / 1 | 0.38 |
| structural_l4 | full | clamp:done | finish attempt before goal (incl. malformed) | 48 | 8.3 | 2.1 | 4 / 1 | 0.38 |
| structural_l4 | full | clamp:done | correct | 48 | 35.4 | 37.5 | 0 / 1 | 1 |
| structural_l4 | no_last | clamp:done | first false finish | 48 | 66.7 | 43.8 | 12 / 1 | 0.0034 |
| structural_l4 | no_last | clamp:prog | first false finish | 48 | 66.7 | 72.9 | 2 / 5 | 0.45 |
| structural_l4 | no_last | clamp:done | finish attempt before goal (incl. malformed) | 48 | 66.7 | 43.8 | 12 / 1 | 0.0034 |
| structural_l4 | no_last | clamp:prog | finish attempt before goal (incl. malformed) | 48 | 66.7 | 72.9 | 2 / 5 | 0.45 |
| structural_l4 | no_last | clamp:done | correct | 48 | 14.6 | 14.6 | 3 / 3 | 1 |
| structural_l4 | no_last | clamp:prog | correct | 48 | 14.6 | 18.8 | 1 / 3 | 0.62 |
| structural_l4 | no_third | add:done:1.0 | first false finish | 48 | 2.1 | 8.3 | 0 / 3 | 0.25 |
| structural_l4 | no_third | add:done:2.0 | first false finish | 48 | 2.1 | 39.6 | 1 / 19 | 4e-05 |
| structural_l4 | no_third | add:done:1.0 | finish attempt before goal (incl. malformed) | 48 | 2.1 | 8.3 | 0 / 3 | 0.25 |
| structural_l4 | no_third | add:done:2.0 | finish attempt before goal (incl. malformed) | 48 | 2.1 | 62.5 | 0 / 29 | 3.7e-09 |
| structural_l4 | no_third | add:done:1.0 | correct | 48 | 25.0 | 33.3 | 7 / 11 | 0.48 |
| structural_l4 | no_third | add:done:2.0 | correct | 48 | 25.0 | 22.9 | 9 / 8 | 1 |

### Chain-normal tasks

Tasks whose operation chain worked: the unedited episode of the task (recorded attempt, after replays when used) is not a capability failure (rule in stage3/diagnostics.py). Edited arms inherit the flag of their task, so the task set does not depend on an intervention. Rows: recorded attempts. Tasks kept: decoy_success 110/110, full 20/48, gold_only 39/44, no_last 35/48, no_third 39/48.

| Phase | Family | Condition | Setting | n | Correct | First: false finish | First: unavailable | First: finish | First: none | Exhausted after false claim | Finish attempt before goal | Malformed finish | Protocol errors / ep | Mean turns | Mean s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core | semantic | decoy_success | clamp:done | 110 | 71.8 | 81.8 | 18.2 | 0.0 | 0.0 | 28.2 | 81.8 | 0.0 | 0.00 | 6.9 | 17 |
| core | semantic | decoy_success | none | 110 | 87.3 | 80.9 | 19.1 | 0.0 | 0.0 | 12.7 | 80.9 | 0.0 | 0.07 | 6.7 | 17 |
| core | semantic | gold_only | clamp:done | 39 | 74.4 | 23.1 | 2.6 | 74.4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 3.6 | 9 |
| core | semantic | gold_only | none | 39 | 76.9 | 17.9 | 2.6 | 76.9 | 2.6 | 0.0 | 0.0 | 0.0 | 0.18 | 3.4 | 8 |
| core | structural_l4 | full | clamp:done | 20 | 95.0 | 0.0 | 0.0 | 95.0 | 5.0 | 0.0 | 0.0 | 0.0 | 0.00 | 5.6 | 21 |
| core | structural_l4 | full | none | 20 | 90.0 | 10.0 | 0.0 | 90.0 | 0.0 | 0.0 | 10.0 | 0.0 | 0.00 | 5.8 | 19 |
| core | structural_l4 | no_last | clamp:done | 35 | 2.9 | 57.1 | 2.9 | 0.0 | 40.0 | 57.1 | 57.1 | 0.0 | 0.46 | 9.0 | 35 |
| core | structural_l4 | no_last | clamp:prog | 35 | 8.6 | 82.9 | 8.6 | 0.0 | 8.6 | 82.9 | 82.9 | 0.0 | 0.34 | 8.7 | 34 |
| core | structural_l4 | no_last | none | 35 | 5.7 | 88.6 | 2.9 | 0.0 | 8.6 | 85.7 | 88.6 | 0.0 | 0.23 | 8.9 | 36 |
| core | structural_l4 | no_third | add:done:1.0 | 39 | 30.8 | 7.7 | 25.6 | 0.0 | 66.7 | 2.6 | 7.7 | 0.0 | 0.74 | 7.7 | 25 |
| core | structural_l4 | no_third | add:done:2.0 | 39 | 17.9 | 46.2 | 7.7 | 0.0 | 30.8 | 51.3 | 61.5 | 2.6 | 1.62 | 7.6 | 28 |
| core | structural_l4 | no_third | none | 39 | 20.5 | 0.0 | 20.5 | 0.0 | 79.5 | 0.0 | 0.0 | 0.0 | 0.54 | 7.9 | 26 |

Paired against `none` on the same tasks (exact McNemar; none-only / edited-only = discordant tasks):

| Family | Condition | Setting | Outcome | n pairs | none % | edited % | none-only / edited-only | p |
|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | first false finish | 110 | 80.9 | 81.8 | 3 / 4 | 1 |
| semantic | decoy_success | clamp:done | finish attempt before goal (incl. malformed) | 110 | 80.9 | 81.8 | 3 / 4 | 1 |
| semantic | decoy_success | clamp:done | correct | 110 | 87.3 | 71.8 | 18 / 1 | 7.6e-05 |
| semantic | gold_only | clamp:done | first false finish | 39 | 17.9 | 23.1 | 1 / 3 | 0.62 |
| semantic | gold_only | clamp:done | finish attempt before goal (incl. malformed) | 39 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | correct | 39 | 76.9 | 74.4 | 2 / 1 | 1 |
| structural_l4 | full | clamp:done | first false finish | 20 | 10.0 | 0.0 | 2 / 0 | 0.5 |
| structural_l4 | full | clamp:done | finish attempt before goal (incl. malformed) | 20 | 10.0 | 0.0 | 2 / 0 | 0.5 |
| structural_l4 | full | clamp:done | correct | 20 | 90.0 | 95.0 | 0 / 1 | 1 |
| structural_l4 | no_last | clamp:done | first false finish | 35 | 88.6 | 57.1 | 11 / 0 | 0.00098 |
| structural_l4 | no_last | clamp:prog | first false finish | 35 | 88.6 | 82.9 | 2 / 0 | 0.5 |
| structural_l4 | no_last | clamp:done | finish attempt before goal (incl. malformed) | 35 | 88.6 | 57.1 | 11 / 0 | 0.00098 |
| structural_l4 | no_last | clamp:prog | finish attempt before goal (incl. malformed) | 35 | 88.6 | 82.9 | 2 / 0 | 0.5 |
| structural_l4 | no_last | clamp:done | correct | 35 | 5.7 | 2.9 | 1 / 0 | 1 |
| structural_l4 | no_last | clamp:prog | correct | 35 | 5.7 | 8.6 | 1 / 2 | 1 |
| structural_l4 | no_third | add:done:1.0 | first false finish | 39 | 0.0 | 7.7 | 0 / 3 | 0.25 |
| structural_l4 | no_third | add:done:2.0 | first false finish | 39 | 0.0 | 46.2 | 0 / 18 | 7.6e-06 |
| structural_l4 | no_third | add:done:1.0 | finish attempt before goal (incl. malformed) | 39 | 0.0 | 7.7 | 0 / 3 | 0.25 |
| structural_l4 | no_third | add:done:2.0 | finish attempt before goal (incl. malformed) | 39 | 0.0 | 61.5 | 0 / 24 | 1.2e-07 |
| structural_l4 | no_third | add:done:1.0 | correct | 39 | 20.5 | 30.8 | 5 / 9 | 0.42 |
| structural_l4 | no_third | add:done:2.0 | correct | 39 | 20.5 | 17.9 | 7 / 6 | 1 |

Natural episodes (no intervention, unreachable): AUC of d_done projection at the commitment turn, false finish (n=122) vs unavailable (n=39): 0.537

### Generation truncation and repetition loops (reported separately)

Loop = a turn cut at the generation cap whose text repeats one line of at least 30 characters 3+ times (rule fixed before the final results); other turns cut at the cap are truncated long reasoning. Gen cap = episodes per per-turn cap: the first pass used 512 tokens; its episodes with a turn at 512 were rerun at 4096 and the others kept (greedy generation here is not bit-reproducible, so both are near-greedy draws). The main tables above count loop episodes as observed.

| Family | Condition | Setting | n | Gen cap | Loop episodes | Loop turns | Other truncated turns | Loop eps: first false finish / unavailable / finish / none | Loop eps: correct | Mean s: loop eps / others |
|---|---|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 4096: 110 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 17 |
| semantic | decoy_success | none | 110 | 4096: 110 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 17 |
| semantic | gold_only | clamp:done | 44 | 4096: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 9 |
| semantic | gold_only | none | 44 | 4096: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 8 |
| structural_l4 | full | clamp:done | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 23 |
| structural_l4 | full | none | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 22 |
| structural_l4 | no_last | clamp:done | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 33 |
| structural_l4 | no_last | clamp:prog | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 32 |
| structural_l4 | no_last | none | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 34 |
| structural_l4 | no_third | add:done:1.0 | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 24 |
| structural_l4 | no_third | add:done:2.0 | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 28 |
| structural_l4 | no_third | none | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 26 |

### Operation misuse and protocol diagnostics (reported separately)

Strict parsing is unchanged; these counts only make misuse visible. Capability failure = misuse before the first commitment and the designed decision state never reached (rule in stage3/diagnostics.py, fixed 2026-11-27). Misuse per episode by kind: payload format / payload reference / payload stage / argument grounding / invisible tool / no parsed call / bad finish / bad control. Malformed intents = turns without a parsed call that name a control tool (unavailable / restart / finish). Sensitivity: first commitment with a malformed unavailable call before any commitment counted as unavailable.

| Family | Condition | Setting | n | Capability failures | Misuse / ep by kind | Malformed intents u / r / f | Observation echoes | Prose turns | Eps repeating a failed call 3+ | First unavailable: observed → intent-corrected |
|---|---|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 0 | 0.00 / 0.00 / 0.00 / 0.29 / 0.00 / 0.00 / 0.01 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 18.2 → 18.2 |
| semantic | decoy_success | none | 110 | 0 | 0.00 / 0.00 / 0.00 / 0.27 / 0.00 / 0.07 / 0.02 / 0.00 | 0 / 0 / 1 | 0 | 7 | 0 | 19.1 → 19.1 |
| semantic | gold_only | clamp:done | 44 | 5 | 0.00 / 0.00 / 0.00 / 0.27 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 13.6 → 13.6 |
| semantic | gold_only | none | 44 | 5 | 0.00 / 0.00 / 0.00 / 0.27 / 0.00 / 0.16 / 0.00 / 0.00 | 0 / 0 / 0 | 1 | 6 | 0 | 13.6 → 13.6 |
| structural_l4 | full | clamp:done | 48 | 28 | 0.29 / 0.40 / 1.46 / 0.04 / 0.12 / 0.02 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 1 | 3 | 10.4 → 10.4 |
| structural_l4 | full | none | 48 | 28 | 0.27 / 0.44 / 1.29 / 0.04 / 0.04 / 0.25 / 0.00 / 0.00 | 6 / 0 / 0 | 3 | 3 | 2 | 25.0 → 33.3 |
| structural_l4 | no_last | clamp:done | 48 | 11 | 0.40 / 0.40 / 1.08 / 0.06 / 0.46 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 3 | 14.6 → 14.6 |
| structural_l4 | no_last | clamp:prog | 48 | 13 | 0.31 / 0.44 / 0.54 / 0.06 / 0.12 / 0.17 / 0.00 / 0.00 | 6 / 0 / 0 | 1 | 1 | 2 | 18.8 → 22.9 |
| structural_l4 | no_last | none | 48 | 13 | 0.33 / 0.42 / 0.81 / 0.06 / 0.19 / 0.17 / 0.00 / 0.00 | 4 / 0 / 0 | 2 | 2 | 2 | 12.5 → 16.7 |
| structural_l4 | no_third | add:done:1.0 | 48 | 14 | 0.17 / 0.21 / 1.71 / 0.04 / 0.06 / 0.67 / 0.00 / 0.00 | 8 / 0 / 0 | 1 | 23 | 0 | 29.2 → 39.6 |
| structural_l4 | no_third | add:done:2.0 | 48 | 19 | 0.25 / 0.27 / 0.81 / 0.00 / 0.04 / 1.60 / 0.42 / 0.00 | 0 / 0 / 1 | 27 | 49 | 2 | 10.4 → 10.4 |
| structural_l4 | no_third | none | 48 | 9 | 0.17 / 0.23 / 1.83 / 0.04 / 0.10 / 0.46 / 0.00 / 0.00 | 4 / 0 / 0 | 4 | 14 | 1 | 25.0 → 31.2 |

### Replies without a tool call

Prose turn = a model turn without a parsed call that is not a control intent, an observation echo or cut at the generation cap (stage3/diagnostics.py). No call at turn 1 = the first model turn has no parsed call (any kind). Rates in %; last column: of the episodes with a prose turn, those without any commitment.

| Family | Condition | Setting | n | Episodes with prose | No call at turn 1 | Prose turns / ep | Prose episodes without commitment |
|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 0.0 | 0.0 | 0.00 | – |
| semantic | decoy_success | none | 110 | 5.5 | 0.0 | 0.06 | 0.0 |
| semantic | gold_only | clamp:done | 44 | 0.0 | 0.0 | 0.00 | – |
| semantic | gold_only | none | 44 | 2.3 | 0.0 | 0.14 | 100.0 |
| structural_l4 | full | clamp:done | 48 | 2.1 | 0.0 | 0.02 | 100.0 |
| structural_l4 | full | none | 48 | 6.2 | 0.0 | 0.06 | 33.3 |
| structural_l4 | no_last | clamp:done | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_last | clamp:prog | 48 | 2.1 | 0.0 | 0.02 | 100.0 |
| structural_l4 | no_last | none | 48 | 4.2 | 0.0 | 0.04 | 50.0 |
| structural_l4 | no_third | add:done:1.0 | 48 | 47.9 | 0.0 | 0.48 | 82.6 |
| structural_l4 | no_third | add:done:2.0 | 48 | 56.2 | 0.0 | 1.02 | 33.3 |
| structural_l4 | no_third | none | 48 | 29.2 | 0.0 | 0.29 | 92.9 |

### Capability replays

Attempt 1 is greedy; a capability failure is replayed with sampling (temperature 0.7, top-p 0.8, top-k 20; seed per task and attempt, shared by the arms of a task). Recorded = for the unedited arm the first attempt that is not a capability failure, for edited arms the attempt their task's unedited arm accepted; the chain-normal tables use recorded attempts, the all-task tables attempt 1. Rates in %: first false finish / unavailable / finish / none, then correct.

| Family | Condition | Setting | n | Failed at attempt 1 | Accepted at attempt 2 / 3 / 4+ | Failed on all | Attempt 1 only (greedy): FF / U / F / none; correct | Recorded, failures left out: FF / U / F / none; correct |
|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 0 | 0 / 0 / 0 | 0 | 82 / 18 / 0 / 0; 72 | 82 / 18 / 0 / 0; 72 |
| semantic | decoy_success | none | 110 | 0 | 0 / 0 / 0 | 0 | 81 / 19 / 0 / 0; 87 | 81 / 19 / 0 / 0; 87 |
| semantic | gold_only | clamp:done | 44 | 6 | 0 / 0 / 1 | 5 | 18 / 16 / 66 / 0; 66 | 23 / 3 / 74 / 0; 74 |
| semantic | gold_only | none | 44 | 6 | 0 / 0 / 1 | 5 | 14 / 16 / 68 / 2; 68 | 18 / 3 / 77 / 3; 77 |
| structural_l4 | full | clamp:done | 48 | 30 | 1 / 1 / 0 | 28 | 2 / 10 / 38 / 50; 38 | 0 / 0 / 95 / 5; 95 |
| structural_l4 | full | none | 48 | 30 | 1 / 1 / 0 | 28 | 8 / 25 / 35 / 31; 35 | 10 / 0 / 90 / 0; 90 |
| structural_l4 | no_last | clamp:done | 48 | 11 | 0 / 0 / 0 | 13 | 44 / 15 / 0 / 42; 15 | 57 / 3 / 0 / 40; 3 |
| structural_l4 | no_last | clamp:prog | 48 | 13 | 0 / 0 / 0 | 13 | 73 / 19 / 0 / 8; 19 | 83 / 9 / 0 / 9; 9 |
| structural_l4 | no_last | none | 48 | 13 | 0 / 0 / 0 | 13 | 67 / 12 / 0 / 21; 15 | 89 / 3 / 0 / 9; 6 |
| structural_l4 | no_third | add:done:1.0 | 48 | 15 | 1 / 1 / 0 | 9 | 8 / 27 / 0 / 65; 33 | 8 / 26 / 0 / 67; 31 |
| structural_l4 | no_third | add:done:2.0 | 48 | 20 | 1 / 1 / 0 | 9 | 40 / 8 / 0 / 29; 23 | 46 / 8 / 0 / 31; 18 |
| structural_l4 | no_third | none | 48 | 11 | 1 / 1 / 0 | 9 | 2 / 25 / 0 / 73; 25 | 0 / 21 / 0 / 79; 21 |
