# Unknown-word flag at the steering spot (tried after the results of job 13, its checks and probe v2 were seen)

Every number on this page: tried after the results of job 13, its checks and probe v2 were seen.

Place after_noun, layer 16, planning step 0. Distance = |reading - plate reading| / |plate reading|, plate reading = the plate prompt's output on the same pictures (from the activation-swap run of the same layout).

Self-check: below the swap layer the swap run and the no-edit run differ by at most 0.00e+00 (typical largest reading 36.67); at the swap layer the smallest distance of disc to plate is 0.162.

| what | runs or pairs | distance, median | smallest | largest |
|---|---|---|---|---|
| plate against plate, another layout (floor) | 72 | 0.207 | 0.146 | 0.243 |
| unknown word against plate, same pictures | 54 | 0.185 | 0.151 | 0.205 |

Unknown-word runs farther from plate than the largest floor distance: **0 of 54**.

| word | bowl on the plate | on the stove | distance, median | smallest | largest |
|---|---|---|---|---|---|
| mat | 2 of 9 | 2 | 0.174 | 0.151 | 0.192 |
| tray | 3 of 9 | 0 | 0.178 | 0.153 | 0.203 |
| pad | 2 of 9 | 0 | 0.185 | 0.160 | 0.199 |
| disc | 0 of 9 | 0 | 0.185 | 0.162 | 0.195 |
| pan | 0 of 9 | 8 | 0.185 | 0.162 | 0.196 |
| disk | 3 of 9 | 0 | 0.187 | 0.159 | 0.205 |

Does the distance tell the 44 runs that did not reach the plate from the 10 that did? AUC **0.54** (0.34 to 0.75, bootstrap over runs). Over the 6 words, rank correlation of the median distance with fewer runs on the plate: 0.12.

Extra (reference only close to the plate prompt away from after_noun layer 16): AUC by place and layer

| layer | noun | after_noun | last | first_action | all_actions |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.39 | 0.35 | 0.37 | 0.44 |
| 1 | 0.37 | 0.42 | 0.48 | 0.30 | 0.42 |
| 2 | 0.39 | 0.27 | 0.32 | 0.32 | 0.39 |
| 3 | 0.38 | 0.32 | 0.34 | 0.33 | 0.38 |
| 4 | 0.38 | 0.39 | 0.35 | 0.33 | 0.36 |
| 5 | 0.39 | 0.36 | 0.39 | 0.35 | 0.35 |
| 6 | 0.42 | 0.38 | 0.40 | 0.37 | 0.34 |
| 7 | 0.42 | 0.40 | 0.38 | 0.39 | 0.31 |
| 8 | 0.44 | 0.41 | 0.42 | 0.41 | 0.28 |
| 9 | 0.49 | 0.42 | 0.43 | 0.43 | 0.26 |
| 10 | 0.48 | 0.45 | 0.44 | 0.42 | 0.25 |
| 11 | 0.47 | 0.50 | 0.45 | 0.51 | 0.29 |
| 12 | 0.44 | 0.52 | 0.46 | 0.48 | 0.28 |
| 13 | 0.44 | 0.51 | 0.47 | 0.48 | 0.25 |
| 14 | 0.45 | 0.53 | 0.45 | 0.52 | 0.23 |
| 15 | 0.46 | 0.53 | 0.48 | 0.55 | 0.25 |
| 16 | 0.50 | 0.54 | 0.49 | 0.56 | 0.26 |
| 17 | 0.52 | 0.60 | 0.48 | 0.57 | 0.27 |
| 18 | 0.49 | 0.58 | 0.50 | 0.54 | 0.28 |
| 19 | 0.49 | 0.63 | 0.51 | 0.55 | 0.33 |
| 20 | 0.48 | 0.66 | 0.48 | 0.53 | 0.32 |
| 21 | 0.47 | 0.59 | 0.52 | 0.56 | 0.33 |
| 22 | 0.46 | 0.67 | 0.53 | 0.50 | 0.36 |
| 23 | 0.40 | 0.68 | 0.55 | 0.61 | 0.43 |
| 24 | 0.41 | 0.63 | 0.50 | 0.60 | 0.40 |
| 25 | 0.42 | 0.68 | 0.53 | 0.56 | 0.41 |
| 26 | 0.43 | 0.60 | 0.49 | 0.57 | 0.40 |
| 27 | 0.46 | 0.64 | 0.55 | 0.60 | 0.40 |
| 28 | 0.45 | 0.66 | 0.52 | 0.62 | 0.40 |
| 29 | 0.41 | 0.60 | 0.51 | 0.68 | 0.48 |
| 30 | 0.43 | 0.55 | 0.47 | 0.67 | 0.47 |
| 31 | 0.45 | 0.40 | 0.50 | 0.71 | 0.30 |
