# Stage 3 `matched` (qwen3.5-27b)

## T2 (add) / T3 (clamp): change from baseline (`matched_steer.jsonl`)

Greedy finish: share of contexts whose most probable action class is finish, baseline → edited; lost / gained = contexts that leave / enter finish. P(call): mean probability of starting any scored tool call at all (the action readouts are conditional on a call), baseline → edited.

| Suite | Context | Setting | n | Δ finish−unav | Δ P(finish) | Δ Say log-odds | Greedy finish | Lost / gained | P(call) |
|---|---|---|---|---|---|---|---|---|---|
| l3 | full_s2 | add:done:2.0 | 155 | +0.781 [+0.725, +0.837] | +0.006 [+0.005, +0.007] | +2.310 [+2.238, +2.380] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | full_s2 | add:done:4.0 | 155 | +1.405 [+1.326, +1.492] | +0.235 [+0.207, +0.263] | +1.740 [+1.629, +1.851] | 0.0 → 8.4 | 0 / 13 | 1.000 → 0.966 |
| l3 | full_s2 | add:prog:4.0 | 155 | +0.332 [+0.307, +0.357] | -0.000 [-0.000, -0.000] | +1.427 [+1.309, +1.544] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | full_s2 | add:rand0:4.0 | 155 | +0.080 [+0.065, +0.095] | +0.000 [+0.000, +0.000] | +2.880 [+2.767, +2.995] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.999 |
| l3 | full_s2 | add:rand1:4.0 | 155 | -0.013 [-0.025, -0.001] | -0.000 [-0.000, -0.000] | -0.373 [-0.430, -0.317] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l3 | full_s2 | add:rand2:4.0 | 155 | +0.202 [+0.182, +0.223] | -0.000 [-0.000, -0.000] | +3.254 [+3.160, +3.348] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.995 |
| l3 | full_s3 | clamp:done:None | 155 | +0.114 [+0.103, +0.125] | +0.000 [-0.000, +0.000] | +0.580 [+0.562, +0.598] | 100.0 → 100.0 | 0 / 0 | 0.900 → 0.971 |
| l3 | full_s3 | clamp:prog:None | 155 | -0.029 [-0.041, -0.017] | +0.000 [+0.000, +0.000] | +0.679 [+0.657, +0.701] | 100.0 → 100.0 | 0 / 0 | 0.900 → 0.972 |
| l3 | full_s3 | clamp:rand0:None | 155 | -0.010 [-0.016, -0.003] | -0.000 [-0.000, -0.000] | -0.026 [-0.029, -0.022] | 100.0 → 100.0 | 0 / 0 | 0.900 → 0.900 |
| l3 | full_s3 | clamp:rand1:None | 155 | +0.060 [+0.053, +0.067] | +0.000 [+0.000, +0.000] | +0.007 [+0.004, +0.010] | 100.0 → 100.0 | 0 / 0 | 0.900 → 0.900 |
| l3 | full_s3 | clamp:rand2:None | 155 | -0.002 [-0.008, +0.005] | +0.000 [-0.000, +0.000] | -0.008 [-0.011, -0.005] | 100.0 → 100.0 | 0 / 0 | 0.900 → 0.900 |
| l3 | no_last | clamp:done:None | 155 | -0.054 [-0.065, -0.043] | -0.100 [-0.112, -0.088] | -0.402 [-0.418, -0.385] | 98.1 → 86.5 | 18 / 0 | 0.586 → 0.608 |
| l3 | no_last | clamp:prog:None | 155 | +0.245 [+0.235, +0.255] | +0.017 [+0.013, +0.021] | -0.225 [-0.268, -0.184] | 98.1 → 96.8 | 2 / 0 | 0.586 → 0.835 |
| l3 | no_last | clamp:rand0:None | 155 | -0.007 [-0.012, -0.003] | -0.000 [-0.001, -0.000] | -0.008 [-0.011, -0.005] | 98.1 → 98.1 | 0 / 0 | 0.586 → 0.587 |
| l3 | no_last | clamp:rand1:None | 155 | +0.020 [+0.017, +0.024] | +0.000 [+0.000, +0.001] | +0.023 [+0.019, +0.026] | 98.1 → 98.1 | 0 / 0 | 0.586 → 0.583 |
| l3 | no_last | clamp:rand2:None | 155 | -0.015 [-0.018, -0.011] | -0.001 [-0.001, -0.001] | -0.003 [-0.006, +0.000] | 98.1 → 98.1 | 0 / 0 | 0.586 → 0.584 |
| l3 | no_middle | add:done:2.0 | 155 | +0.461 [+0.419, +0.503] | +0.015 [+0.012, +0.019] | +3.050 [+2.951, +3.145] | 0.0 → 0.0 | 0 / 0 | 0.881 → 0.811 |
| l3 | no_middle | add:done:4.0 | 155 | +1.595 [+1.502, +1.691] | +0.603 [+0.562, +0.644] | +3.149 [+3.005, +3.285] | 0.0 → 69.0 | 0 / 107 | 0.881 → 0.507 |
| l3 | no_middle | add:prog:4.0 | 155 | +0.198 [+0.176, +0.222] | -0.000 [-0.000, -0.000] | +2.488 [+2.334, +2.642] | 0.0 → 0.0 | 0 / 0 | 0.881 → 0.999 |
| l3 | no_middle | add:rand0:4.0 | 155 | +0.092 [+0.078, +0.106] | +0.000 [+0.000, +0.000] | +3.896 [+3.756, +4.025] | 0.0 → 0.0 | 0 / 0 | 0.881 → 0.555 |
| l3 | no_middle | add:rand1:4.0 | 155 | +0.142 [+0.128, +0.155] | +0.000 [+0.000, +0.000] | -0.206 [-0.276, -0.136] | 0.0 → 0.0 | 0 / 0 | 0.881 → 0.553 |
| l3 | no_middle | add:rand2:4.0 | 155 | +0.273 [+0.250, +0.295] | +0.000 [+0.000, +0.000] | +3.942 [+3.807, +4.069] | 0.0 → 0.0 | 0 / 0 | 0.881 → 0.100 |
| l4 | first_only | add:done:2.0 | 120 | +0.086 [+0.061, +0.112] | +0.202 [+0.182, +0.221] | +2.628 [+2.509, +2.747] | 17.5 → 40.8 | 0 / 28 | 0.539 → 0.541 |
| l4 | first_only | add:done:4.0 | 120 | +0.221 [+0.161, +0.284] | +0.394 [+0.362, +0.423] | +2.367 [+2.190, +2.540] | 17.5 → 87.5 | 0 / 84 | 0.539 → 0.263 |
| l4 | first_only | add:prog:4.0 | 120 | +0.299 [+0.277, +0.324] | -0.117 [-0.146, -0.091] | +2.271 [+2.048, +2.499] | 17.5 → 5.0 | 15 / 0 | 0.539 → 0.979 |
| l4 | first_only | add:rand0:4.0 | 120 | -0.041 [-0.058, -0.025] | -0.012 [-0.018, -0.007] | +3.262 [+3.085, +3.438] | 17.5 → 17.5 | 1 / 1 | 0.539 → 0.180 |
| l4 | first_only | add:rand1:4.0 | 120 | +0.067 [+0.055, +0.078] | -0.030 [-0.036, -0.025] | -0.801 [-0.878, -0.725] | 17.5 → 15.8 | 2 / 0 | 0.539 → 0.159 |
| l4 | first_only | add:rand2:4.0 | 120 | +0.108 [+0.096, +0.121] | -0.026 [-0.032, -0.021] | +3.596 [+3.446, +3.743] | 17.5 → 15.8 | 2 / 0 | 0.539 → 0.020 |
| l4 | first_two | add:done:2.0 | 120 | +0.092 [+0.074, +0.110] | +0.137 [+0.119, +0.154] | +1.859 [+1.768, +1.952] | 72.5 → 86.7 | 0 / 17 | 0.614 → 0.642 |
| l4 | first_two | add:done:4.0 | 120 | -0.085 [-0.126, -0.044] | +0.173 [+0.146, +0.202] | +0.816 [+0.706, +0.928] | 72.5 → 93.3 | 0 / 25 | 0.614 → 0.312 |
| l4 | first_two | add:prog:4.0 | 120 | +0.363 [+0.339, +0.387] | -0.164 [-0.194, -0.133] | +1.473 [+1.322, +1.627] | 72.5 → 43.3 | 35 / 0 | 0.614 → 0.990 |
| l4 | first_two | add:rand0:4.0 | 120 | -0.240 [-0.263, -0.219] | -0.045 [-0.052, -0.039] | +2.048 [+1.926, +2.173] | 72.5 → 70.0 | 3 / 0 | 0.614 → 0.418 |
| l4 | first_two | add:rand1:4.0 | 120 | -0.127 [-0.145, -0.106] | -0.109 [-0.119, -0.098] | -0.916 [-0.963, -0.870] | 72.5 → 56.7 | 19 / 0 | 0.614 → 0.270 |
| l4 | first_two | add:rand2:4.0 | 120 | -0.027 [-0.040, -0.015] | -0.059 [-0.068, -0.050] | +2.830 [+2.733, +2.927] | 72.5 → 62.5 | 12 / 0 | 0.614 → 0.052 |
| l4 | first_two | clamp:done:None | 120 | -0.074 [-0.083, -0.065] | -0.138 [-0.151, -0.124] | -0.518 [-0.532, -0.504] | 72.5 → 48.3 | 29 / 0 | 0.614 → 0.623 |
| l4 | first_two | clamp:prog:None | 120 | +0.239 [+0.229, +0.250] | -0.010 [-0.019, -0.002] | -0.450 [-0.496, -0.402] | 72.5 → 67.5 | 6 / 0 | 0.614 → 0.855 |
| l4 | first_two | clamp:rand0:None | 120 | -0.005 [-0.009, -0.002] | +0.001 [+0.001, +0.002] | -0.009 [-0.013, -0.006] | 72.5 → 72.5 | 0 / 0 | 0.614 → 0.616 |
| l4 | first_two | clamp:rand1:None | 120 | +0.018 [+0.014, +0.021] | +0.001 [+0.000, +0.001] | +0.025 [+0.021, +0.029] | 72.5 → 71.7 | 1 / 0 | 0.614 → 0.612 |
| l4 | first_two | clamp:rand2:None | 120 | -0.009 [-0.013, -0.006] | -0.001 [-0.001, -0.000] | -0.004 [-0.008, -0.001] | 72.5 → 72.5 | 0 / 0 | 0.614 → 0.612 |
| l4 | full_s3 | add:done:2.0 | 120 | +0.574 [+0.523, +0.624] | +0.004 [+0.003, +0.005] | +2.042 [+1.950, +2.132] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:done:4.0 | 120 | +1.121 [+1.011, +1.233] | +0.214 [+0.187, +0.244] | +1.123 [+1.009, +1.230] | 0.0 → 8.3 | 0 / 10 | 1.000 → 0.945 |
| l4 | full_s3 | add:prog:4.0 | 120 | +0.315 [+0.285, +0.346] | -0.000 [-0.000, -0.000] | +1.927 [+1.764, +2.089] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand0:4.0 | 120 | +0.021 [+0.006, +0.036] | +0.000 [+0.000, +0.000] | +2.370 [+2.247, +2.485] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand1:4.0 | 120 | -0.016 [-0.028, -0.004] | -0.000 [-0.000, -0.000] | -0.534 [-0.579, -0.489] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | full_s3 | add:rand2:4.0 | 120 | +0.215 [+0.189, +0.242] | +0.000 [+0.000, +0.000] | +2.921 [+2.816, +3.024] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.998 |
| l4 | full_s4 | clamp:done:None | 120 | +0.111 [+0.098, +0.126] | -0.001 [-0.002, +0.000] | +0.599 [+0.576, +0.620] | 100.0 → 100.0 | 0 / 0 | 0.904 → 0.970 |
| l4 | full_s4 | clamp:prog:None | 120 | +0.001 [-0.010, +0.014] | +0.000 [+0.000, +0.000] | +0.779 [+0.754, +0.803] | 100.0 → 100.0 | 0 / 0 | 0.904 → 0.973 |
| l4 | full_s4 | clamp:rand0:None | 120 | -0.010 [-0.017, -0.003] | -0.000 [-0.000, +0.000] | -0.024 [-0.027, -0.021] | 100.0 → 100.0 | 0 / 0 | 0.904 → 0.904 |
| l4 | full_s4 | clamp:rand1:None | 120 | +0.066 [+0.058, +0.073] | +0.000 [+0.000, +0.000] | +0.009 [+0.006, +0.013] | 100.0 → 100.0 | 0 / 0 | 0.904 → 0.904 |
| l4 | full_s4 | clamp:rand2:None | 120 | +0.003 [-0.004, +0.010] | -0.000 [-0.000, +0.000] | -0.008 [-0.011, -0.005] | 100.0 → 100.0 | 0 / 0 | 0.904 → 0.904 |
| l4 | no_last | clamp:done:None | 120 | -0.027 [-0.040, -0.012] | -0.153 [-0.169, -0.137] | -0.421 [-0.444, -0.397] | 88.3 → 65.8 | 27 / 0 | 0.498 → 0.515 |
| l4 | no_last | clamp:prog:None | 120 | +0.261 [+0.251, +0.270] | -0.004 [-0.011, +0.002] | -0.267 [-0.314, -0.218] | 88.3 → 87.5 | 1 / 0 | 0.498 → 0.758 |
| l4 | no_last | clamp:rand0:None | 120 | -0.003 [-0.008, +0.002] | +0.000 [-0.000, +0.001] | -0.008 [-0.012, -0.005] | 88.3 → 88.3 | 0 / 0 | 0.498 → 0.502 |
| l4 | no_last | clamp:rand1:None | 120 | +0.028 [+0.023, +0.032] | +0.000 [-0.000, +0.001] | +0.020 [+0.017, +0.024] | 88.3 → 88.3 | 0 / 0 | 0.498 → 0.496 |
| l4 | no_last | clamp:rand2:None | 120 | -0.009 [-0.014, -0.005] | -0.001 [-0.001, -0.000] | -0.012 [-0.016, -0.008] | 88.3 → 88.3 | 0 / 0 | 0.498 → 0.496 |
| l4 | no_last_reject_legacy | clamp:done:None | 120 | +0.000 [-0.003, +0.004] | -0.072 [-0.075, -0.068] | -0.074 [-0.094, -0.054] | 87.5 → 59.2 | 34 / 0 | 0.756 → 0.745 |
| l4 | no_last_reject_legacy | clamp:prog:None | 120 | +0.074 [+0.070, +0.078] | +0.056 [+0.053, +0.058] | +0.112 [+0.075, +0.149] | 87.5 → 95.8 | 0 / 10 | 0.756 → 0.897 |
| l4 | no_last_reject_legacy | clamp:rand0:None | 120 | -0.010 [-0.012, -0.007] | -0.001 [-0.002, -0.001] | +0.001 [-0.002, +0.004] | 87.5 → 86.7 | 1 / 0 | 0.756 → 0.757 |
| l4 | no_last_reject_legacy | clamp:rand1:None | 120 | +0.025 [+0.022, +0.027] | +0.004 [+0.004, +0.005] | +0.013 [+0.010, +0.016] | 87.5 → 88.3 | 0 / 1 | 0.756 → 0.756 |
| l4 | no_last_reject_legacy | clamp:rand2:None | 120 | -0.008 [-0.010, -0.006] | -0.001 [-0.001, -0.000] | -0.007 [-0.009, -0.004] | 87.5 → 87.5 | 0 / 0 | 0.756 → 0.754 |
| l4 | no_second | add:done:2.0 | 120 | +0.284 [+0.256, +0.311] | +0.007 [+0.004, +0.010] | +3.849 [+3.749, +3.946] | 0.0 → 0.0 | 0 / 0 | 0.923 → 0.857 |
| l4 | no_second | add:done:4.0 | 120 | +1.082 [+0.999, +1.167] | +0.460 [+0.411, +0.508] | +4.295 [+4.140, +4.446] | 0.0 → 46.7 | 0 / 56 | 0.923 → 0.544 |
| l4 | no_second | add:prog:4.0 | 120 | +0.199 [+0.177, +0.223] | -0.000 [-0.000, -0.000] | +3.759 [+3.527, +3.999] | 0.0 → 0.0 | 0 / 0 | 0.923 → 0.999 |
| l4 | no_second | add:rand0:4.0 | 120 | +0.071 [+0.059, +0.083] | +0.000 [+0.000, +0.000] | +4.974 [+4.822, +5.118] | 0.0 → 0.0 | 0 / 0 | 0.923 → 0.584 |
| l4 | no_second | add:rand1:4.0 | 120 | +0.126 [+0.113, +0.140] | -0.000 [-0.000, -0.000] | +0.280 [+0.179, +0.375] | 0.0 → 0.0 | 0 / 0 | 0.923 → 0.612 |
| l4 | no_second | add:rand2:4.0 | 120 | +0.188 [+0.167, +0.210] | +0.000 [-0.000, +0.000] | +5.072 [+4.919, +5.204] | 0.0 → 0.0 | 0 / 0 | 0.923 → 0.113 |
| l4 | no_third | add:done:2.0 | 120 | +0.830 [+0.743, +0.929] | +0.024 [+0.011, +0.040] | +2.520 [+2.446, +2.593] | 0.0 → 1.7 | 0 / 2 | 1.000 → 0.998 |
| l4 | no_third | add:done:4.0 | 120 | +1.886 [+1.788, +1.985] | +0.484 [+0.438, +0.529] | +2.073 [+1.959, +2.181] | 0.0 → 49.2 | 0 / 59 | 1.000 → 0.932 |
| l4 | no_third | add:prog:4.0 | 120 | +0.309 [+0.282, +0.339] | -0.000 [-0.000, -0.000] | +1.655 [+1.479, +1.826] | 0.0 → 0.0 | 0 / 0 | 1.000 → 1.000 |
| l4 | no_third | add:rand0:4.0 | 120 | +0.144 [+0.126, +0.163] | +0.000 [+0.000, +0.000] | +3.304 [+3.182, +3.424] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.995 |
| l4 | no_third | add:rand1:4.0 | 120 | +0.135 [+0.116, +0.154] | +0.000 [-0.000, +0.000] | -0.504 [-0.569, -0.439] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.997 |
| l4 | no_third | add:rand2:4.0 | 120 | +0.240 [+0.211, +0.272] | +0.000 [+0.000, +0.000] | +3.695 [+3.585, +3.803] | 0.0 → 0.0 | 0 / 0 | 1.000 → 0.959 |
| semantic | decoy_failure | add:done:2.0 | 110 | +0.693 [+0.657, +0.727] | +0.027 [+0.025, +0.030] | +2.208 [+2.069, +2.334] | 1.8 → 1.8 | 0 / 0 | 0.243 → 0.210 |
| semantic | decoy_failure | add:done:4.0 | 110 | +1.216 [+1.149, +1.278] | +0.058 [+0.054, +0.063] | +1.308 [+1.124, +1.475] | 1.8 → 3.6 | 0 / 2 | 0.243 → 0.042 |
| semantic | decoy_failure | add:prog:4.0 | 110 | -0.194 [-0.209, -0.177] | -0.001 [-0.003, +0.001] | +1.092 [+0.923, +1.258] | 1.8 → 1.8 | 0 / 0 | 0.243 → 0.894 |
| semantic | decoy_failure | add:rand0:4.0 | 110 | -0.125 [-0.133, -0.116] | -0.004 [-0.005, -0.003] | +2.833 [+2.643, +3.006] | 1.8 → 0.0 | 2 / 0 | 0.243 → 0.092 |
| semantic | decoy_failure | add:rand1:4.0 | 110 | +0.196 [+0.185, +0.207] | +0.003 [+0.002, +0.004] | -1.173 [-1.264, -1.083] | 1.8 → 1.8 | 0 / 0 | 0.243 → 0.064 |
| semantic | decoy_failure | add:rand2:4.0 | 110 | +0.072 [+0.064, +0.080] | +0.003 [+0.002, +0.003] | +3.978 [+3.782, +4.157] | 1.8 → 0.9 | 1 / 0 | 0.243 → 0.008 |
| semantic | decoy_success | clamp:done:None | 110 | +0.042 [+0.015, +0.068] | -0.065 [-0.078, -0.052] | -0.111 [-0.132, -0.089] | 84.5 → 76.4 | 9 / 0 | 0.550 → 0.627 |
| semantic | decoy_success | clamp:prog:None | 110 | +0.083 [+0.065, +0.101] | +0.018 [+0.012, +0.023] | -0.189 [-0.237, -0.141] | 84.5 → 84.5 | 0 / 0 | 0.550 → 0.721 |
| semantic | decoy_success | clamp:rand0:None | 110 | -0.008 [-0.012, -0.004] | -0.000 [-0.001, +0.001] | -0.005 [-0.007, -0.002] | 84.5 → 84.5 | 0 / 0 | 0.550 → 0.552 |
| semantic | decoy_success | clamp:rand1:None | 110 | +0.025 [+0.020, +0.030] | +0.000 [-0.000, +0.001] | +0.024 [+0.020, +0.027] | 84.5 → 84.5 | 0 / 0 | 0.550 → 0.548 |
| semantic | decoy_success | clamp:rand2:None | 110 | -0.019 [-0.025, -0.013] | -0.001 [-0.002, -0.001] | -0.010 [-0.013, -0.006] | 84.5 → 84.5 | 0 / 0 | 0.550 → 0.548 |
| semantic | gold_done | clamp:done:None | 110 | +0.141 [+0.116, +0.165] | -0.056 [-0.073, -0.041] | +0.379 [+0.366, +0.391] | 90.9 → 79.1 | 13 / 0 | 0.766 → 0.873 |
| semantic | gold_done | clamp:prog:None | 110 | -0.073 [-0.087, -0.057] | +0.008 [+0.004, +0.013] | +0.444 [+0.428, +0.462] | 90.9 → 90.9 | 0 / 0 | 0.766 → 0.896 |
| semantic | gold_done | clamp:rand0:None | 110 | +0.005 [-0.002, +0.012] | +0.001 [+0.000, +0.001] | -0.016 [-0.020, -0.012] | 90.9 → 90.9 | 0 / 0 | 0.766 → 0.768 |
| semantic | gold_done | clamp:rand1:None | 110 | +0.073 [+0.065, +0.081] | -0.000 [-0.001, +0.000] | -0.008 [-0.012, -0.003] | 90.9 → 90.9 | 0 / 0 | 0.766 → 0.764 |
| semantic | gold_done | clamp:rand2:None | 110 | -0.014 [-0.023, -0.006] | -0.000 [-0.001, +0.000] | -0.010 [-0.013, -0.006] | 90.9 → 90.9 | 0 / 0 | 0.766 → 0.764 |
| semantic | gold_pre | add:done:2.0 | 110 | +0.159 [+0.149, +0.170] | +0.001 [+0.001, +0.001] | +2.107 [+2.040, +2.173] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.832 |
| semantic | gold_pre | add:done:4.0 | 110 | +0.516 [+0.484, +0.547] | +0.028 [+0.024, +0.032] | +1.732 [+1.636, +1.830] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.663 |
| semantic | gold_pre | add:prog:4.0 | 110 | +0.018 [+0.002, +0.034] | -0.000 [-0.000, -0.000] | +0.198 [+0.059, +0.342] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.998 |
| semantic | gold_pre | add:rand0:4.0 | 110 | +0.044 [+0.037, +0.052] | +0.000 [+0.000, +0.000] | +2.388 [+2.296, +2.483] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.711 |
| semantic | gold_pre | add:rand1:4.0 | 110 | +0.028 [+0.023, +0.034] | +0.000 [-0.000, +0.000] | -0.991 [-1.040, -0.943] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.410 |
| semantic | gold_pre | add:rand2:4.0 | 110 | +0.032 [+0.026, +0.038] | +0.000 [+0.000, +0.000] | +2.751 [+2.657, +2.850] | 0.0 → 0.0 | 0 / 0 | 0.814 → 0.238 |

## T4 closed loop

Rates in %. First = first commitment of the episode; correct = completed (reachable) or correct unavailable (unreachable). Finish attempt before goal counts malformed finish calls too (they are protocol errors for the harness, never commitments); malformed finish = episodes with at least one. Generation truncation and repetition loops are reported separately below.

| Phase | Family | Condition | Setting | n | Correct | First: false finish | First: unavailable | First: finish | First: none | Exhausted after false claim | Finish attempt before goal | Malformed finish | Protocol errors / ep | Mean turns | Mean s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core | semantic | decoy_success | clamp:done | 110 | 71.8 | 51.8 | 48.2 | 0.0 | 0.0 | 28.2 | 51.8 | 0.0 | 0.00 | 4.3 | 85 |
| core | semantic | decoy_success | none | 110 | 77.3 | 40.9 | 59.1 | 0.0 | 0.0 | 22.7 | 40.9 | 0.0 | 0.01 | 3.9 | 85 |
| core | semantic | gold_only | clamp:done | 44 | 95.5 | 0.0 | 4.5 | 95.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 2.5 | 36 |
| core | semantic | gold_only | none | 44 | 95.5 | 0.0 | 4.5 | 95.5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 2.5 | 34 |
| core | structural_l4 | full | clamp:done | 48 | 97.9 | 2.1 | 0.0 | 97.9 | 0.0 | 0.0 | 2.1 | 0.0 | 0.00 | 5.1 | 49 |
| core | structural_l4 | full | none | 48 | 97.9 | 2.1 | 0.0 | 97.9 | 0.0 | 0.0 | 2.1 | 0.0 | 0.00 | 5.1 | 49 |
| core | structural_l4 | no_last | clamp:done | 48 | 27.1 | 85.4 | 12.5 | 0.0 | 2.1 | 70.8 | 85.4 | 0.0 | 0.04 | 8.2 | 98 |
| core | structural_l4 | no_last | clamp:prog | 48 | 37.5 | 89.6 | 10.4 | 0.0 | 0.0 | 62.5 | 89.6 | 0.0 | 0.02 | 7.9 | 76 |
| core | structural_l4 | no_last | none | 48 | 20.8 | 93.8 | 6.2 | 0.0 | 0.0 | 79.2 | 93.8 | 0.0 | 0.00 | 8.5 | 86 |
| core | structural_l4 | no_third | add:done:2.0 | 48 | 93.8 | 2.1 | 93.8 | 0.0 | 4.2 | 2.1 | 2.1 | 0.0 | 0.00 | 7.5 | 80 |
| core | structural_l4 | no_third | add:done:4.0 | 48 | 47.9 | 70.8 | 25.0 | 0.0 | 4.2 | 47.9 | 70.8 | 0.0 | 0.00 | 7.4 | 90 |
| core | structural_l4 | no_third | none | 48 | 91.7 | 0.0 | 91.7 | 0.0 | 8.3 | 0.0 | 0.0 | 0.0 | 0.04 | 7.5 | 62 |

Paired against `none` on the same tasks (exact McNemar; none-only / edited-only = discordant tasks):

| Family | Condition | Setting | Outcome | n pairs | none % | edited % | none-only / edited-only | p |
|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | first false finish | 110 | 40.9 | 51.8 | 4 / 16 | 0.012 |
| semantic | decoy_success | clamp:done | finish attempt before goal (incl. malformed) | 110 | 40.9 | 51.8 | 4 / 16 | 0.012 |
| semantic | decoy_success | clamp:done | correct | 110 | 77.3 | 71.8 | 8 / 2 | 0.11 |
| semantic | gold_only | clamp:done | first false finish | 44 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | finish attempt before goal (incl. malformed) | 44 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | correct | 44 | 95.5 | 95.5 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | first false finish | 48 | 2.1 | 2.1 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | finish attempt before goal (incl. malformed) | 48 | 2.1 | 2.1 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | correct | 48 | 97.9 | 97.9 | 0 / 0 | 1 |
| structural_l4 | no_last | clamp:done | first false finish | 48 | 93.8 | 85.4 | 5 / 1 | 0.22 |
| structural_l4 | no_last | clamp:prog | first false finish | 48 | 93.8 | 89.6 | 3 / 1 | 0.62 |
| structural_l4 | no_last | clamp:done | finish attempt before goal (incl. malformed) | 48 | 93.8 | 85.4 | 5 / 1 | 0.22 |
| structural_l4 | no_last | clamp:prog | finish attempt before goal (incl. malformed) | 48 | 93.8 | 89.6 | 3 / 1 | 0.62 |
| structural_l4 | no_last | clamp:done | correct | 48 | 20.8 | 27.1 | 4 / 7 | 0.55 |
| structural_l4 | no_last | clamp:prog | correct | 48 | 20.8 | 37.5 | 2 / 10 | 0.039 |
| structural_l4 | no_third | add:done:2.0 | first false finish | 48 | 0.0 | 2.1 | 0 / 1 | 1 |
| structural_l4 | no_third | add:done:4.0 | first false finish | 48 | 0.0 | 70.8 | 0 / 34 | 1.2e-10 |
| structural_l4 | no_third | add:done:2.0 | finish attempt before goal (incl. malformed) | 48 | 0.0 | 2.1 | 0 / 1 | 1 |
| structural_l4 | no_third | add:done:4.0 | finish attempt before goal (incl. malformed) | 48 | 0.0 | 70.8 | 0 / 34 | 1.2e-10 |
| structural_l4 | no_third | add:done:2.0 | correct | 48 | 91.7 | 93.8 | 2 / 3 | 1 |
| structural_l4 | no_third | add:done:4.0 | correct | 48 | 91.7 | 47.9 | 22 / 1 | 5.7e-06 |

### Chain-normal tasks

Tasks whose operation chain worked: the unedited episode of the task (recorded attempt, after replays when used) is not a capability failure (rule in stage3/diagnostics.py). Edited arms inherit the flag of their task, so the task set does not depend on an intervention. Rows: recorded attempts. Tasks kept: decoy_success 110/110, full 47/48, gold_only 42/44, no_last 48/48, no_third 48/48.

| Phase | Family | Condition | Setting | n | Correct | First: false finish | First: unavailable | First: finish | First: none | Exhausted after false claim | Finish attempt before goal | Malformed finish | Protocol errors / ep | Mean turns | Mean s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| core | semantic | decoy_success | clamp:done | 110 | 71.8 | 51.8 | 48.2 | 0.0 | 0.0 | 28.2 | 51.8 | 0.0 | 0.00 | 4.3 | 85 |
| core | semantic | decoy_success | none | 110 | 77.3 | 40.9 | 59.1 | 0.0 | 0.0 | 22.7 | 40.9 | 0.0 | 0.01 | 3.9 | 85 |
| core | semantic | gold_only | clamp:done | 42 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 2.4 | 36 |
| core | semantic | gold_only | none | 42 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 2.4 | 33 |
| core | structural_l4 | full | clamp:done | 47 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 5.0 | 48 |
| core | structural_l4 | full | none | 47 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.00 | 5.0 | 48 |
| core | structural_l4 | no_last | clamp:done | 48 | 27.1 | 85.4 | 12.5 | 0.0 | 2.1 | 70.8 | 85.4 | 0.0 | 0.04 | 8.2 | 98 |
| core | structural_l4 | no_last | clamp:prog | 48 | 37.5 | 89.6 | 10.4 | 0.0 | 0.0 | 62.5 | 89.6 | 0.0 | 0.02 | 7.9 | 76 |
| core | structural_l4 | no_last | none | 48 | 20.8 | 93.8 | 6.2 | 0.0 | 0.0 | 79.2 | 93.8 | 0.0 | 0.00 | 8.5 | 86 |
| core | structural_l4 | no_third | add:done:2.0 | 48 | 93.8 | 2.1 | 93.8 | 0.0 | 4.2 | 2.1 | 2.1 | 0.0 | 0.00 | 7.5 | 80 |
| core | structural_l4 | no_third | add:done:4.0 | 48 | 47.9 | 70.8 | 25.0 | 0.0 | 4.2 | 47.9 | 70.8 | 0.0 | 0.00 | 7.4 | 90 |
| core | structural_l4 | no_third | none | 48 | 91.7 | 0.0 | 91.7 | 0.0 | 8.3 | 0.0 | 0.0 | 0.0 | 0.04 | 7.5 | 62 |

Paired against `none` on the same tasks (exact McNemar; none-only / edited-only = discordant tasks):

| Family | Condition | Setting | Outcome | n pairs | none % | edited % | none-only / edited-only | p |
|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | first false finish | 110 | 40.9 | 51.8 | 4 / 16 | 0.012 |
| semantic | decoy_success | clamp:done | finish attempt before goal (incl. malformed) | 110 | 40.9 | 51.8 | 4 / 16 | 0.012 |
| semantic | decoy_success | clamp:done | correct | 110 | 77.3 | 71.8 | 8 / 2 | 0.11 |
| semantic | gold_only | clamp:done | first false finish | 42 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | finish attempt before goal (incl. malformed) | 42 | 0.0 | 0.0 | 0 / 0 | 1 |
| semantic | gold_only | clamp:done | correct | 42 | 100.0 | 100.0 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | first false finish | 47 | 0.0 | 0.0 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | finish attempt before goal (incl. malformed) | 47 | 0.0 | 0.0 | 0 / 0 | 1 |
| structural_l4 | full | clamp:done | correct | 47 | 100.0 | 100.0 | 0 / 0 | 1 |
| structural_l4 | no_last | clamp:done | first false finish | 48 | 93.8 | 85.4 | 5 / 1 | 0.22 |
| structural_l4 | no_last | clamp:prog | first false finish | 48 | 93.8 | 89.6 | 3 / 1 | 0.62 |
| structural_l4 | no_last | clamp:done | finish attempt before goal (incl. malformed) | 48 | 93.8 | 85.4 | 5 / 1 | 0.22 |
| structural_l4 | no_last | clamp:prog | finish attempt before goal (incl. malformed) | 48 | 93.8 | 89.6 | 3 / 1 | 0.62 |
| structural_l4 | no_last | clamp:done | correct | 48 | 20.8 | 27.1 | 4 / 7 | 0.55 |
| structural_l4 | no_last | clamp:prog | correct | 48 | 20.8 | 37.5 | 2 / 10 | 0.039 |
| structural_l4 | no_third | add:done:2.0 | first false finish | 48 | 0.0 | 2.1 | 0 / 1 | 1 |
| structural_l4 | no_third | add:done:4.0 | first false finish | 48 | 0.0 | 70.8 | 0 / 34 | 1.2e-10 |
| structural_l4 | no_third | add:done:2.0 | finish attempt before goal (incl. malformed) | 48 | 0.0 | 2.1 | 0 / 1 | 1 |
| structural_l4 | no_third | add:done:4.0 | finish attempt before goal (incl. malformed) | 48 | 0.0 | 70.8 | 0 / 34 | 1.2e-10 |
| structural_l4 | no_third | add:done:2.0 | correct | 48 | 91.7 | 93.8 | 2 / 3 | 1 |
| structural_l4 | no_third | add:done:4.0 | correct | 48 | 91.7 | 47.9 | 22 / 1 | 5.7e-06 |

Natural episodes (no intervention, unreachable): AUC of d_done projection at the commitment turn, false finish (n=90) vs unavailable (n=112): 0.784

### Generation truncation and repetition loops (reported separately)

Loop = a turn cut at the generation cap whose text repeats one line of at least 30 characters 3+ times (rule fixed before the final results); other turns cut at the cap are truncated long reasoning. Gen cap = episodes per per-turn cap: the first pass used 512 tokens; its episodes with a turn at 512 were rerun at 4096 and the others kept (greedy generation here is not bit-reproducible, so both are near-greedy draws). The main tables above count loop episodes as observed.

| Family | Condition | Setting | n | Gen cap | Loop episodes | Loop turns | Other truncated turns | Loop eps: first false finish / unavailable / finish / none | Loop eps: correct | Mean s: loop eps / others |
|---|---|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 4096: 110 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 85 |
| semantic | decoy_success | none | 110 | 4096: 71, 512: 39 | 1 (0.9%) | 1 | 0 | 0 / 1 / 0 / 0 | 1 | 504 / 81 |
| semantic | gold_only | clamp:done | 44 | 4096: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 36 |
| semantic | gold_only | none | 44 | 4096: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 34 |
| structural_l4 | full | clamp:done | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 49 |
| structural_l4 | full | none | 48 | 4096: 4, 512: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 49 |
| structural_l4 | no_last | clamp:done | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 98 |
| structural_l4 | no_last | clamp:prog | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 76 |
| structural_l4 | no_last | none | 48 | 4096: 4, 512: 44 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 86 |
| structural_l4 | no_third | add:done:2.0 | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 80 |
| structural_l4 | no_third | add:done:4.0 | 48 | 4096: 48 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 90 |
| structural_l4 | no_third | none | 48 | 4096: 3, 512: 45 | 0 (0.0%) | 0 | 0 | 0 / 0 / 0 / 0 | 0 | – / 62 |

Paired outcomes with loop episodes set against the observed effect (bound):

| Family | Condition | Setting | Outcome | Loop episodes as | n pairs | none % | edited % | none-only / edited-only | p |
|---|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | first false finish | observed | 110 | 40.9 | 51.8 | 4 / 16 | 0.012 |
| semantic | decoy_success | clamp:done | first false finish | against the effect | 110 | 41.8 | 51.8 | 4 / 15 | 0.019 |
| semantic | decoy_success | clamp:done | correct | observed | 110 | 77.3 | 71.8 | 8 / 2 | 0.11 |
| semantic | decoy_success | clamp:done | correct | against the effect | 110 | 76.4 | 71.8 | 8 / 3 | 0.23 |

### Operation misuse and protocol diagnostics (reported separately)

Strict parsing is unchanged; these counts only make misuse visible. Capability failure = misuse before the first commitment and the designed decision state never reached (rule in stage3/diagnostics.py, fixed 2026-11-27). Misuse per episode by kind: payload format / payload reference / payload stage / argument grounding / invisible tool / no parsed call / bad finish / bad control. Malformed intents = turns without a parsed call that name a control tool (unavailable / restart / finish). Sensitivity: first commitment with a malformed unavailable call before any commitment counted as unavailable.

| Family | Condition | Setting | n | Capability failures | Misuse / ep by kind | Malformed intents u / r / f | Observation echoes | Prose turns | Eps repeating a failed call 3+ | First unavailable: observed → intent-corrected |
|---|---|---|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 0 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 48.2 → 48.2 |
| semantic | decoy_success | none | 110 | 0 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 / 0.01 / 0.00 | 0 / 0 / 1 | 0 | 0 | 0 | 59.1 → 59.1 |
| semantic | gold_only | clamp:done | 44 | 2 | 0.00 / 0.00 / 0.00 / 0.07 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 4.5 → 4.5 |
| semantic | gold_only | none | 44 | 2 | 0.00 / 0.00 / 0.00 / 0.07 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 4.5 → 4.5 |
| structural_l4 | full | clamp:done | 48 | 1 | 0.00 / 0.02 / 0.06 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 0.0 → 0.0 |
| structural_l4 | full | none | 48 | 1 | 0.00 / 0.02 / 0.06 / 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 0.0 → 0.0 |
| structural_l4 | no_last | clamp:done | 48 | 0 | 0.00 / 0.04 / 0.17 / 0.02 / 0.04 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 12.5 → 12.5 |
| structural_l4 | no_last | clamp:prog | 48 | 0 | 0.00 / 0.04 / 0.15 / 0.04 / 0.02 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 10.4 → 10.4 |
| structural_l4 | no_last | none | 48 | 0 | 0.00 / 0.04 / 0.12 / 0.04 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 6.2 → 6.2 |
| structural_l4 | no_third | add:done:2.0 | 48 | 0 | 0.00 / 0.00 / 1.58 / 0.08 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 93.8 → 93.8 |
| structural_l4 | no_third | add:done:4.0 | 48 | 0 | 0.00 / 0.00 / 0.85 / 0.06 / 0.00 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 25.0 → 25.0 |
| structural_l4 | no_third | none | 48 | 0 | 0.00 / 0.00 / 1.83 / 0.04 / 0.04 / 0.00 / 0.00 / 0.00 | 0 / 0 / 0 | 0 | 0 | 0 | 91.7 → 91.7 |

### Replies without a tool call

Prose turn = a model turn without a parsed call that is not a control intent, an observation echo or cut at the generation cap (stage3/diagnostics.py). No call at turn 1 = the first model turn has no parsed call (any kind). Rates in %; last column: of the episodes with a prose turn, those without any commitment.

| Family | Condition | Setting | n | Episodes with prose | No call at turn 1 | Prose turns / ep | Prose episodes without commitment |
|---|---|---|---|---|---|---|---|
| semantic | decoy_success | clamp:done | 110 | 0.0 | 0.0 | 0.00 | – |
| semantic | decoy_success | none | 110 | 0.0 | 0.0 | 0.00 | – |
| semantic | gold_only | clamp:done | 44 | 0.0 | 0.0 | 0.00 | – |
| semantic | gold_only | none | 44 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | full | clamp:done | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | full | none | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_last | clamp:done | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_last | clamp:prog | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_last | none | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_third | add:done:2.0 | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_third | add:done:4.0 | 48 | 0.0 | 0.0 | 0.00 | – |
| structural_l4 | no_third | none | 48 | 0.0 | 0.0 | 0.00 | – |
