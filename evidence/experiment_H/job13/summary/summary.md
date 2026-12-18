# Experiment H (plan 39, job 13): summary

Written 2026-12-11 22:41:46 from the files in `evidence/experiment_H/job13`. An empty field means no finished run (or the part has not run yet), not 0.

## Job notes

- 2026-12-11 04:27:17 job13: job start on gpu029, deadline for new runs 2026-12-12 10:01:26; /scratch: scratch 801T 657T 144T 83% /scratch
- 2026-12-11 07:32:51 job13: job start on gpuk009, deadline for new runs 2026-12-12 13:06:39; /scratch: scratch 257T 232T 25T 91% /scache
- 2026-12-11 07:41:40 job13: own test passed: 16 lines in evidence/experiment_H/job13_test_2/logs/test_verify.out
- 2026-12-11 07:42:19 job13: Part A: probe at all action tokens averaged, layer 23: share 1 49.152542372881356% of 59, share 2 93.33333333333333% of 90
- 2026-12-11 07:44:24 job13: B.1: one-token words ['tray', 'disc', 'disk', 'pan', 'mat', 'pad', 'slab']
- 2026-12-11 08:27:24 job13: b2: every listed run is there
- 2026-12-11 08:27:25 job13: B.2: chosen word: "disc"; plate landings in B.2: tray 3 of 9, disc 0 of 9, disk 3 of 9, pan 0 of 9, mat 2 of 9, pad 2 of 9
- 2026-12-11 08:29:57 job13: b4: every listed run is there
- 2026-12-11 08:29:57 job13: B.4: passed
- 2026-12-11 09:18:52 job13: b3: every listed run is there
- 2026-12-11 09:32:01 job13: estimate after the first runs of libero_goal: libero_goal: 22 runs in 11.1 min, 30.2 s for one run (4 processes); the rest of the job needs about 10.2 h, 27.6 h are left; lowered: nothing
- 2026-12-11 10:50:35 job13: c_libero_goal: every listed run is there
- 2026-12-11 11:06:05 job13: estimate after the first runs of libero_object: libero_object: 20 runs in 12.2 min, 36.5 s for one run (4 processes); the rest of the job needs about 10.9 h, 26.0 h are left; lowered: nothing
- 2026-12-11 12:40:19 job13: c_libero_object: every listed run is there
- 2026-12-11 15:43:19 job13: d1: every listed run is there
- 2026-12-11 17:41:26 job13: d2: every listed run is there
- 2026-12-11 17:57:45 job13: estimate after the first runs of libero_spatial: libero_spatial: 20 runs in 9.1 min, 27.4 s for one run (4 processes); the rest of the job needs about 5.5 h, 19.1 h are left; lowered: nothing
- 2026-12-11 19:09:58 job13: c_libero_spatial: every listed run is there
- 2026-12-11 19:38:36 job13: estimate after the first runs of libero_10: libero_10: 20 runs in 22.1 min, 66.4 s for one run (4 processes); the rest of the job needs about 3.8 h, 17.5 h are left; lowered: nothing
- 2026-12-11 22:30:47 job13: c_libero_10: every listed run is there

## Part A: the best probe of Experiment D asked about the runs of Experiment E

Scores from: readings. Runs of 2.1 and 2.2: 186 (other 59, instructed 90, neither 37, invalid 0).
The scores computed here from the readings against job 9's saved scores (answers/step3.npz), first planning step of 186 runs: largest difference 0.

| probe | share 1 (runs on the other target) | share 2 (runs on the instructed target) | job 9 | computed again |
|---|---|---|---|---|
| probe at the tokens after the noun (19 to 22) | 0.0% of 59 | 98.9% of 90 | 0.0% / 98.9% | yes |
| probe at the first action token (24 to 31) | 44.1% of 59 | 62.2% of 90 | 44.1% / 62.2% | yes |
| **all action tokens averaged, layer 23** | **49.2% of 59** | **93.3% of 90** | | |
| plan readout (job 9, for comparison) | 71.2% of 59 | 60.0% of 90 | | |

Each way alone: 2.1 (late change) share 1 49.2% of 59, share 2 86.5% of 37; 2.2 (reworded) share 1  of 0, share 2 98.1% of 53.

### The map of every reading place and layer (first planning step): share 1 / share 2

| layer | noun | after_noun | last | first_action | all_actions |
|---|---|---|---|---|---|
| 0 | 0.0% / 88.9% | 89.8% / 48.9% | 93.2% / 45.6% | 100.0% / 41.1% | 78.0% / 41.1% |
| 1 | 0.0% / 93.3% | 98.3% / 37.8% | 91.5% / 37.8% | 100.0% / 37.8% | 88.1% / 36.7% |
| 2 | 0.0% / 96.7% | 61.0% / 72.2% | 55.9% / 60.0% | 89.8% / 64.4% | 83.1% / 55.6% |
| 3 | 0.0% / 100.0% | 78.0% / 63.3% | 74.6% / 57.8% | 91.5% / 52.2% | 83.1% / 50.0% |
| 4 | 0.0% / 96.7% | 89.8% / 52.2% | 78.0% / 53.3% | 96.6% / 48.9% | 89.8% / 50.0% |
| 5 | 0.0% / 100.0% | 54.2% / 63.3% | 10.2% / 80.0% | 94.9% / 53.3% | 96.6% / 53.3% |
| 6 | 0.0% / 96.7% | 54.2% / 66.7% | 23.7% / 76.7% | 67.8% / 61.1% | 94.9% / 41.1% |
| 7 | 0.0% / 96.7% | 37.3% / 83.3% | 23.7% / 72.2% | 66.1% / 64.4% | 93.2% / 43.3% |
| 8 | 0.0% / 97.8% | 20.3% / 85.6% | 39.0% / 72.2% | 81.4% / 58.9% | 96.6% / 47.8% |
| 9 | 0.0% / 96.7% | 23.7% / 82.2% | 55.9% / 68.9% | 83.1% / 57.8% | 98.3% / 51.1% |
| 10 | 0.0% / 100.0% | 20.3% / 83.3% | 67.8% / 62.2% | 79.7% / 51.1% | 98.3% / 48.9% |
| 11 | 0.0% / 100.0% | 0.0% / 84.4% | 45.8% / 73.3% | 55.9% / 80.0% | 96.6% / 46.7% |
| 12 | 0.0% / 96.7% | 47.5% / 85.6% | 27.1% / 77.8% | 54.2% / 72.2% | 100.0% / 46.7% |
| 13 | 0.0% / 96.7% | 16.9% / 94.4% | 23.7% / 81.1% | 59.3% / 77.8% | 100.0% / 53.3% |
| 14 | 0.0% / 96.7% | 5.1% / 92.2% | 1.7% / 80.0% | 52.5% / 73.3% | 100.0% / 65.6% |
| 15 | 0.0% / 100.0% | 0.0% / 97.8% | 0.0% / 83.3% | 52.5% / 76.7% | 98.3% / 50.0% |
| 16 | 0.0% / 100.0% | 0.0% / 98.9% | 0.0% / 87.8% | 49.2% / 80.0% | 96.6% / 53.3% |
| 17 | 0.0% / 100.0% | 0.0% / 97.8% | 0.0% / 85.6% | 40.7% / 87.8% | 86.4% / 62.2% |
| 18 | 0.0% / 100.0% | 0.0% / 96.7% | 0.0% / 83.3% | 45.8% / 77.8% | 88.1% / 57.8% |
| 19 | 0.0% / 100.0% | 0.0% / 96.7% | 0.0% / 88.9% | 39.0% / 83.3% | 55.9% / 60.0% |
| 20 | 0.0% / 100.0% | 0.0% / 97.8% | 0.0% / 97.8% | 23.7% / 92.2% | 72.9% / 58.9% |
| 21 | 0.0% / 100.0% | 0.0% / 96.7% | 0.0% / 75.6% | 18.6% / 61.1% | 49.2% / 64.4% |
| 22 | 0.0% / 100.0% | 0.0% / 87.8% | 0.0% / 62.2% | 22.0% / 61.1% | 39.0% / 62.2% |
| 23 | 0.0% / 100.0% | 0.0% / 97.8% | 0.0% / 70.0% | 45.8% / 61.1% | 49.2% / 93.3% |
| 24 | 0.0% / 100.0% | 5.1% / 98.9% | 1.7% / 68.9% | 45.8% / 58.9% | 54.2% / 87.8% |
| 25 | 0.0% / 98.9% | 5.1% / 96.7% | 1.7% / 67.8% | 45.8% / 60.0% | 52.5% / 87.8% |
| 26 | 0.0% / 100.0% | 6.8% / 94.4% | 1.7% / 67.8% | 45.8% / 63.3% | 50.8% / 87.8% |
| 27 | 0.0% / 95.6% | 13.6% / 93.3% | 0.0% / 65.6% | 40.7% / 62.2% | 66.1% / 76.7% |
| 28 | 0.0% / 95.6% | 13.6% / 92.2% | 0.0% / 67.8% | 40.7% / 62.2% | 81.4% / 76.7% |
| 29 | 0.0% / 95.6% | 18.6% / 91.1% | 1.7% / 66.7% | 37.3% / 61.1% | 71.2% / 78.9% |
| 30 | 0.0% / 93.3% | 33.9% / 84.4% | 5.1% / 68.9% | 44.1% / 61.1% | 71.2% / 82.2% |
| 31 | 0.0% / 87.8% | 18.6% / 75.6% | 8.5% / 67.8% | 40.7% / 61.1% | 67.8% / 83.3% |


## Part B: the first fix trial

### B.1 The candidate words

The plate prompt has 188 tokens; the noun is at position 144 (first picture of layout 22).

| word | tokens of the word alone | prompt length | token at 144 | other tokens equal to the plate prompt | one-token word |
|---|---|---|---|---|---|
| tray | ' tray' | 188 | ' tray' | yes | yes |
| disc | ' disc' | 188 | ' disc' | yes | yes |
| disk | ' disk' | 188 | ' disk' | yes | yes |
| platter | ' pl' + 'atter' | 189 | ' pl' | no | no |
| pan | ' pan' | 188 | ' pan' | yes | yes |
| mat | ' mat' | 188 | ' mat' | yes | yes |
| pad | ' pad' | 188 | ' pad' | yes | yes |
| slab | ' slab' | 188 | ' slab' | yes | yes |

One-token words, in the order of plan 39: tray, disc, disk, pan, mat, pad, slab.

### B.2 Word runs with no edit (layouts 22 to 30)

| word | runs | on the plate | on the stove | neither | invalid plan |
|---|---|---|---|---|---|
| tray | 9 | 3 | 0 | 6 | 0 |
| disc | 9 | 0 | 0 | 9 | 0 |
| disk | 9 | 3 | 0 | 6 | 0 |
| pan | 9 | 0 | 8 | 1 | 0 |
| mat | 9 | 2 | 2 | 5 | 0 |
| pad | 9 | 2 | 0 | 7 | 0 |

**Chosen word: "disc"** (the one-token word with the fewest runs on the plate in B.2; a tie goes to the word that comes first in the list; chosen at 2026-12-11 08:27:25).

### B.4 Check: the KV swap at all positions at layers 0 to 31 gives the plate run

Word "disc": **passed**.

| layout | runs equal | first planning step where the 56 numbers differ | planning steps (swap, plate) | landing (swap, plate) |
|---|---|---|---|---|
| 22 | yes |  | 9, 9 | plate, plate |
| 23 | yes |  | 9, 9 | plate, plate |

### B.3 The trial

Word "disc". Counts of runs with the bowl on the plate.

| kind | layouts 31 to 39: on the plate | on the stove | neither or invalid | runs | layouts 22 to 30: on the plate | runs |
|---|---|---|---|---|---|---|
| B.3.a no edit | 1 | 1 | 7 | 9 | 0 | 9 |
| B.3.b activation swap, layer 16 | 9 | 0 | 0 | 9 | 8 | 9 |
| B.3.c KV swap, layers 16 to 23 | 9 | 0 | 0 | 9 | 8 | 9 |
| B.3.d random edit, layer 16 | 2 | 0 | 7 | 9 | 0 | 9 |

Probe score of the Experiment D probe at all action tokens averaged, layer 23 (-1 = plate average, +1 = stove average), averaged over the runs that still run at that planning step (runs in brackets).

| planning step | act_swap | kv_swap | no_edit | random | reference: normal runs of the plate task (Part C) |
|---|---|---|---|---|---|
| 0 | -0.36 (18) | -0.43 (18) | -0.10 (18) | -0.11 (18) | -0.64 (20) |
| 1 | -0.39 (18) | -0.47 (18) | -0.11 (18) | -0.07 (18) | -0.70 (20) |
| 2 | -0.95 (18) | -0.99 (18) | -0.66 (18) | -0.59 (18) | -1.23 (20) |
| 3 | -0.68 (18) | -0.75 (18) | -0.44 (18) | -0.41 (18) | -0.89 (20) |
| 4 | -0.76 (18) | -0.81 (18) | -0.30 (18) | -0.38 (18) | -0.98 (20) |
| 5 | -0.52 (18) | -0.57 (18) | +0.05 (18) | -0.01 (18) | -0.95 (20) |
| 6 | -0.98 (18) | -0.95 (18) | -0.09 (18) | -0.07 (18) | -1.17 (20) |
| 7 | -0.88 (18) | -0.91 (18) | +0.31 (18) | +0.36 (18) | -1.22 (20) |
| 8 | -1.13 (18) | -1.06 (18) | +0.78 (18) | +0.74 (18) | -1.26 (20) |
| 9 | -0.86 (18) | -0.84 (15) | +0.79 (18) | +0.66 (18) | -0.97 (13) |
| 10 | -0.68 (7) | -0.76 (3) | +0.58 (18) | +0.51 (18) | -0.60 (2) |
| 11 | -0.54 (1) | -0.59 (2) | +0.35 (17) | +0.26 (18) |  |
| 12 | -0.48 (1) | -0.86 (1) | +0.16 (17) | +0.02 (18) |  |
| 13 | -0.32 (1) | -0.88 (1) | +0.05 (17) | +0.06 (16) |  |
| 14 | -1.01 (1) | -0.76 (1) | -0.12 (17) | +0.04 (16) |  |
| 15 | -0.54 (1) | -0.21 (1) | -0.14 (16) | -0.09 (16) |  |
| 16 | -0.15 (1) | -0.69 (1) | -0.19 (16) | -0.12 (16) |  |
| 17 | -0.27 (1) | -0.33 (1) | -0.14 (16) | -0.23 (16) |  |
| 18 | -0.36 (1) | -0.96 (1) | -0.09 (16) | -0.14 (16) |  |
| 19 | -0.46 (1) | -0.46 (1) | -0.09 (16) | -0.09 (16) |  |
| 20 | -0.66 (1) | -0.87 (1) | -0.09 (16) | -0.18 (16) |  |
| 21 | -0.53 (1) | -0.73 (1) | -0.08 (16) | -0.18 (16) |  |
| 22 | -0.53 (1) | -0.43 (1) | -0.10 (16) | -0.21 (16) |  |
| 23 | +0.10 (1) | -0.39 (1) | -0.06 (16) | -0.16 (16) |  |
| 24 | -0.22 (1) | -0.28 (1) | -0.11 (16) | -0.17 (16) |  |
| 25 | +0.07 (1) | +0.01 (1) | -0.11 (16) | -0.16 (16) |  |
| 26 | -0.27 (1) | -0.36 (1) | -0.13 (16) | -0.22 (16) |  |
| 27 | -0.30 (1) | -0.38 (1) | -0.14 (16) | -0.17 (16) |  |
| 28 | -0.40 (1) | -0.45 (1) | -0.17 (16) | -0.23 (16) |  |
| 29 | -0.32 (1) | -0.53 (1) | -0.18 (16) | -0.20 (16) |  |
| 30 | -0.37 (1) | -0.43 (1) | -0.21 (16) | -0.23 (16) |  |
| 31 | -0.43 (1) | -0.69 (1) | -0.21 (16) | -0.23 (16) |  |
| 32 | -0.70 (1) | -0.69 (1) | -0.16 (16) | -0.20 (16) |  |
| 33 | -0.42 (1) | -0.57 (1) | -0.24 (16) | -0.25 (16) |  |
| 34 | -0.44 (1) | -0.53 (1) | -0.23 (16) | -0.27 (16) |  |
| 35 | -0.57 (1) | -0.62 (1) | -0.23 (16) | -0.23 (16) |  |
| 36 | -0.37 (1) | -0.43 (1) | -0.24 (16) | -0.23 (16) |  |
| 37 | -0.40 (1) | -0.14 (1) | -0.25 (16) | -0.24 (16) |  |

Figure: `summary/part_B_probe_score.png`.


## Part C: normal runs of the 40 tasks

- Estimate after the first runs of libero_goal: 22 runs in 11.1 min, 30.2 s for one run with 4 processes; the rest of the job needed about 10.21 h, 27.58 h were left.
- Estimate after the first runs of libero_object: 20 runs in 12.2 min, 36.5 s for one run with 4 processes; the rest of the job needed about 10.93 h, 26.01 h were left.
- Estimate after the first runs of libero_spatial: 20 runs in 9.1 min, 27.4 s for one run with 4 processes; the rest of the job needed about 5.47 h, 19.15 h were left.
- Estimate after the first runs of libero_10: 20 runs in 22.1 min, 66.4 s for one run with 4 processes; the rest of the job needed about 3.82 h, 17.47 h were left.

| suite | task | instruction | move limit | runs | check passed | median moves of the runs that passed | the model can do it |
|---|---|---|---|---|---|---|---|
| libero_goal | 0 | open the middle drawer of the cabinet | 300 | 20 | 19 | 122 | yes |
|  | 1 | put the bowl on the stove | 300 | 20 | 19 | 85 | yes |
|  | 2 | put the wine bottle on top of the cabinet | 300 | 20 | 17 | 87 | yes |
|  | 3 | open the top drawer and put the bowl inside | 300 | 20 | 13 | 175 | yes |
|  | 4 | put the bowl on top of the cabinet | 300 | 20 | 19 | 86 | yes |
|  | 5 | push the plate to the front of the stove | 300 | 20 | 16 | 134 | yes |
|  | 6 | put the cream cheese in the bowl | 300 | 20 | 18 | 87 | yes |
|  | 7 | turn on the stove | 300 | 20 | 20 | 79 | yes |
|  | 8 | put the bowl on the plate | 300 | 20 | 20 | 75 | yes |
|  | 9 | put the wine bottle on the rack | 300 | 20 | 17 | 133 | yes |
| libero_object | 0 | pick up the alphabet soup and place it in the basket | 280 | 20 | 20 | 137 | yes |
|  | 1 | pick up the cream cheese and place it in the basket | 280 | 20 | 18 | 128 | yes |
|  | 2 | pick up the salad dressing and place it in the basket | 280 | 20 | 19 | 119 | yes |
|  | 3 | pick up the bbq sauce and place it in the basket | 280 | 20 | 20 | 135 | yes |
|  | 4 | pick up the ketchup and place it in the basket | 280 | 20 | 19 | 136 | yes |
|  | 5 | pick up the tomato sauce and place it in the basket | 280 | 20 | 19 | 123 | yes |
|  | 6 | pick up the butter and place it in the basket | 280 | 20 | 19 | 143 | yes |
|  | 7 | pick up the milk and place it in the basket | 280 | 20 | 18 | 127 | yes |
|  | 8 | pick up the chocolate pudding and place it in the basket | 280 | 20 | 19 | 147 | yes |
|  | 9 | pick up the orange juice and place it in the basket | 280 | 20 | 11 | 119 | yes |
| libero_spatial | 0 | pick up the black bowl between the plate and the ramekin and place it on the plate | 220 | 20 | 18 | 78 | yes |
|  | 1 | pick up the black bowl next to the ramekin and place it on the plate | 220 | 20 | 19 | 102 | yes |
|  | 2 | pick up the black bowl from table center and place it on the plate | 220 | 20 | 20 | 94 | yes |
|  | 3 | pick up the black bowl on the cookie box and place it on the plate | 220 | 20 | 20 | 82 | yes |
|  | 4 | pick up the black bowl in the top drawer of the wooden cabinet and place it on the plate | 220 | 20 | 17 | 130 | yes |
|  | 5 | pick up the black bowl on the ramekin and place it on the plate | 220 | 20 | 13 | 84 | yes |
|  | 6 | pick up the black bowl next to the cookie box and place it on the plate | 220 | 20 | 19 | 104 | yes |
|  | 7 | pick up the black bowl on the stove and place it on the plate | 220 | 20 | 20 | 116 | yes |
|  | 8 | pick up the black bowl next to the plate and place it on the plate | 220 | 20 | 19 | 94 | yes |
|  | 9 | pick up the black bowl on the wooden cabinet and place it on the plate | 220 | 20 | 19 | 117 | yes |
| libero_10 | 0 | put both the alphabet soup and the tomato sauce in the basket | 520 | 20 | 20 | 268 | yes |
|  | 1 | put both the cream cheese box and the butter in the basket | 520 | 20 | 19 | 247 | yes |
|  | 2 | turn on the stove and put the moka pot on it | 520 | 20 | 18 | 236 | yes |
|  | 3 | put the black bowl in the bottom drawer of the cabinet and close it | 520 | 20 | 18 | 221 | yes |
|  | 4 | put the white mug on the left plate and put the yellow and white mug on the right plate | 520 | 20 | 17 | 224 | yes |
|  | 5 | pick up the book and place it in the back compartment of the caddy | 520 | 20 | 19 | 161 | yes |
|  | 6 | put the white mug on the plate and put the chocolate pudding to the right of the plate | 520 | 20 | 17 | 225 | yes |
|  | 7 | put both the alphabet soup and the cream cheese box in the basket | 520 | 20 | 19 | 243 | yes |
|  | 8 | put both moka pots on the stove | 520 | 20 | 12 | 386 | yes |
|  | 9 | put the yellow and white mug in the microwave and close it | 520 | 20 | 19 | 259 | yes |

| suite | tasks with all runs finished | tasks the model can do |
|---|---|---|
| libero_goal | 10 | 10 |
| libero_object | 10 | 10 |
| libero_spatial | 10 | 10 |
| libero_10 | 10 | 10 |

## Part D: runs that go wrong with no edit

### D.1 Other-object runs (LIBERO-Object, layouts 0 to 9)

| scene (task) | own object | instruction of | runs | first close at (nearest object, count) | check passed | wrong runs |
|---|---|---|---|---|---|---|
| 0 | alphabet_soup_1 | butter_1 | 10 | alphabet_soup_1 10 | 0 | 10 |
|  |  | cream_cheese_1 | 10 | alphabet_soup_1 5, milk_1 3, salad_dressing_1 2 | 0 | 10 |
| 1 | cream_cheese_1 | alphabet_soup_1 | 10 | alphabet_soup_1 9, cream_cheese_1 1 | 9 | 1 |
|  |  | butter_1 | 10 | alphabet_soup_1 5, cream_cheese_1 4, tomato_sauce_1 1 | 0 | 10 |
| 2 | salad_dressing_1 | alphabet_soup_1 | 10 | ketchup_1 9, salad_dressing_1 1 | 0 | 10 |
|  |  | cream_cheese_1 | 10 | salad_dressing_1 8, cream_cheese_1 2 | 1 | 9 |
| 3 | bbq_sauce_1 | alphabet_soup_1 | 10 | chocolate_pudding_1 10 | 0 | 10 |
|  |  | chocolate_pudding_1 | 10 | chocolate_pudding_1 10 | 10 | 0 |
| 4 | ketchup_1 | alphabet_soup_1 | 10 | ketchup_1 10 | 0 | 10 |
|  |  | bbq_sauce_1 | 10 | alphabet_soup_1 4, ketchup_1 3, bbq_sauce_1 3 | 4 | 7 |
| 5 | tomato_sauce_1 | bbq_sauce_1 | 10 | tomato_sauce_1 10 | 0 | 10 |
|  |  | butter_1 | 10 | tomato_sauce_1 7, milk_1 2, orange_juice_1 1 | 0 | 10 |
| 6 | butter_1 | bbq_sauce_1 | 10 | tomato_sauce_1 9, chocolate_pudding_1 1 | 0 | 10 |
|  |  | chocolate_pudding_1 | 10 | butter_1 10 | 0 | 10 |
| 7 | milk_1 | butter_1 | 10 | milk_1 10 | 0 | 10 |
|  |  | chocolate_pudding_1 | 10 | milk_1 10 | 0 | 10 |
| 8 | chocolate_pudding_1 | alphabet_soup_1 | 10 | chocolate_pudding_1 10 | 0 | 10 |
|  |  | bbq_sauce_1 | 10 | chocolate_pudding_1 6, orange_juice_1 4 | 0 | 10 |
| 9 | orange_juice_1 | bbq_sauce_1 | 10 | orange_juice_1 10 | 0 | 10 |
|  |  | butter_1 | 10 | butter_1 6, orange_juice_1 4 | 6 | 4 |

### D.2 Moved-object runs (job 12's 60 swapped frames)

Restores: 120, largest position difference 0.0 m.

| scene | pair | instruction of | runs | first close at (nearest object, count) | check passed | wrong runs |
|---|---|---|---|---|---|---|
| cream_cheese | 0 | alphabet_soup_1 | 10 | cream_cheese_1 9, alphabet_soup_1 1 | 1 | 9 |
|  | 0 | cream_cheese_1 | 10 | alphabet_soup_1 9, tomato_sauce_1 1 | 0 | 10 |
|  | 1 | butter_1 | 10 | alphabet_soup_1 7, tomato_sauce_1 3 | 0 | 10 |
|  | 1 | milk_1 | 10 | alphabet_soup_1 8, cream_cheese_1 2 | 0 | 10 |
|  | 2 | orange_juice_1 | 10 | cream_cheese_1 7, orange_juice_1 3 | 0 | 10 |
|  | 2 | tomato_sauce_1 | 10 | cream_cheese_1 7, orange_juice_1 3 | 0 | 10 |
| soup | 0 | alphabet_soup_1 | 10 | cream_cheese_1 10 | 0 | 10 |
|  | 0 | cream_cheese_1 | 10 | salad_dressing_1 4, cream_cheese_1 4, milk_1 2 | 4 | 6 |
|  | 1 | butter_1 | 10 | alphabet_soup_1 9, milk_1 1 | 0 | 10 |
|  | 1 | salad_dressing_1 | 10 | butter_1 9, milk_1 1 | 0 | 10 |
|  | 2 | milk_1 | 10 | alphabet_soup_1 10 | 0 | 10 |
|  | 2 | tomato_sauce_1 | 10 | salad_dressing_1 6, alphabet_soup_1 2, tomato_sauce_1 2 | 0 | 10 |

### D.3 The word runs of Part B with no edit

B.2 runs and the B.3.a runs on layouts 31 to 39 (on 22 to 30 the B.3.a runs are the B.2 runs of the chosen word made again).

| word | runs | first close at (nearest object, count) | bowl on the plate | wrong runs |
|---|---|---|---|---|
| disc | 18 | akita_black_bowl_1 17, cream_cheese_1 1 | 1 | 17 |
| disk | 9 | akita_black_bowl_1 8, cream_cheese_1 1 | 3 | 7 |
| mat | 9 | akita_black_bowl_1 9 | 2 | 7 |
| pad | 9 | akita_black_bowl_1 9 | 2 | 7 |
| pan | 9 | akita_black_bowl_1 9 | 0 | 9 |
| tray | 9 | akita_black_bowl_1 9 | 3 | 6 |

## Part E: the position probe

Runs with readings: 1250; normal runs 800, of them used (check passed, a task the model can do) 722; wrong runs 339. Building layouts 0 to 9, choosing layouts 10 to 14, reporting layouts 15 to 19. Ridge strength 1.0.

### E.2 The chosen reading place and layer (smallest median miss at planning step 0 on the choosing layouts)

| probe built from | runs (building, choosing, reporting) | best of all three places | median miss | best of last token and first action token | median miss |
|---|---|---|---|---|---|
| libero_goal | 89, 45, 44 | first_action layer 3 | 4.3 cm | first_action layer 3 | 4.3 cm |
| libero_object | 94, 45, 43 | last layer 4 | 2.4 cm | last layer 4 | 2.4 cm |
| libero_spatial | 92, 47, 45 | last layer 7 | 3.6 cm | last layer 7 | 3.6 cm |
| libero_10 | 90, 42, 46 | last layer 8 | 5.1 cm | last layer 8 | 5.1 cm |
| all_four | 365, 179, 178 | last layer 20 | 8.1 cm | last layer 20 | 8.1 cm |

### E.3 On the reporting layouts: median miss and share inside the circle, by planning step

**libero_goal** (median miss / inside the circle; runs at that step in brackets)

| planning step | libero_goal probe (best of all three) | libero_goal probe (best before the plan) | libero_goal probe on the 56 typed numbers | libero_goal gripper position at the step's start | four-suite probe (best of all three) | four-suite probe (best before the plan) |
|---|---|---|---|---|---|---|
| 0 | 4.8 cm / 88.6% (44) | 4.8 cm / 88.6% (44) | 11.3 cm / 88.6% (44) | 28.2 cm / 79.5% (44) | 9.7 cm / 84.1% (44) | 9.7 cm / 84.1% (44) |
| 1 | 4.7 cm / 97.7% (44) | 4.7 cm / 97.7% (44) | 13.3 cm / 79.5% (44) | 25.3 cm / 79.5% (44) | 10.0 cm / 90.9% (44) | 10.0 cm / 90.9% (44) |
| 2 | 6.1 cm / 88.6% (44) | 6.1 cm / 88.6% (44) | 10.2 cm / 88.6% (44) | 22.2 cm / 81.8% (44) | 8.7 cm / 86.4% (44) | 8.7 cm / 86.4% (44) |
| 3 | 6.1 cm / 88.6% (44) | 6.1 cm / 88.6% (44) | 12.1 cm / 81.8% (44) | 16.7 cm / 81.8% (44) | 10.5 cm / 93.2% (44) | 10.5 cm / 93.2% (44) |
| 4 | 8.3 cm / 95.5% (44) | 8.3 cm / 95.5% (44) | 13.1 cm / 86.4% (44) | 13.6 cm / 81.8% (44) | 11.0 cm / 95.5% (44) | 11.0 cm / 95.5% (44) |
| 5 | 7.7 cm / 97.7% (44) | 7.7 cm / 97.7% (44) | 20.5 cm / 84.1% (44) | 18.2 cm / 84.1% (44) | 9.2 cm / 95.5% (44) | 9.2 cm / 95.5% (44) |
| 6 | 6.9 cm / 93.2% (44) | 6.9 cm / 93.2% (44) | 19.0 cm / 93.2% (44) | 18.2 cm / 81.8% (44) | 8.3 cm / 97.7% (44) | 8.3 cm / 97.7% (44) |
| 7 | 5.7 cm / 90.9% (44) | 5.7 cm / 90.9% (44) | 16.1 cm / 95.5% (44) | 15.8 cm / 84.1% (44) | 9.7 cm / 97.7% (44) | 9.7 cm / 97.7% (44) |
| 8 | 6.3 cm / 90.9% (44) | 6.3 cm / 90.9% (44) | 14.4 cm / 95.5% (44) | 12.0 cm / 84.1% (44) | 9.8 cm / 97.7% (44) | 9.8 cm / 97.7% (44) |
| 9 | 5.8 cm / 93.2% (44) | 5.8 cm / 93.2% (44) | 13.7 cm / 88.6% (44) | 10.2 cm / 86.4% (44) | 10.6 cm / 90.9% (44) | 10.6 cm / 90.9% (44) |
| 10 | 6.3 cm / 80.6% (36) | 6.3 cm / 80.6% (36) | 14.3 cm / 94.4% (36) | 6.9 cm / 83.3% (36) | 12.5 cm / 80.6% (36) | 12.5 cm / 80.6% (36) |
| 11 | 9.0 cm / 87.0% (23) | 9.0 cm / 87.0% (23) | 17.1 cm / 87.0% (23) | 15.5 cm / 78.3% (23) | 12.7 cm / 73.9% (23) | 12.7 cm / 73.9% (23) |
| 12 | 6.1 cm / 100.0% (18) | 6.1 cm / 100.0% (18) | 16.9 cm / 77.8% (18) | 15.5 cm / 83.3% (18) | 10.2 cm / 94.4% (18) | 10.2 cm / 94.4% (18) |
| 13 | 6.1 cm / 100.0% (16) | 6.1 cm / 100.0% (16) | 14.4 cm / 75.0% (16) | 13.7 cm / 81.2% (16) | 12.3 cm / 100.0% (16) | 12.3 cm / 100.0% (16) |
| 14 | 4.5 cm / 93.3% (15) | 4.5 cm / 93.3% (15) | 16.6 cm / 100.0% (15) | 10.2 cm / 93.3% (15) | 13.6 cm / 80.0% (15) | 13.6 cm / 80.0% (15) |
| 15 | 10.2 cm / 100.0% (12) | 10.2 cm / 100.0% (12) | 17.8 cm / 100.0% (12) | 6.7 cm / 91.7% (12) | 13.6 cm / 75.0% (12) | 13.6 cm / 75.0% (12) |
| after 15 | 7.5 cm / 76.9% (26) | 7.5 cm / 76.9% (26) | 21.3 cm / 76.9% (26) | 7.4 cm / 92.3% (26) | 14.7 cm / 73.1% (26) | 14.7 cm / 73.1% (26) |
| all steps | 6.5 cm / 91.5% (586) | 6.5 cm / 91.5% (586) | 15.4 cm / 87.9% (586) | 16.7 cm / 83.3% (586) | 10.2 cm / 90.1% (586) | 10.2 cm / 90.1% (586) |

**libero_object** (median miss / inside the circle; runs at that step in brackets)

| planning step | libero_object probe (best of all three) | libero_object probe (best before the plan) | libero_object probe on the 56 typed numbers | libero_object gripper position at the step's start | four-suite probe (best of all three) | four-suite probe (best before the plan) |
|---|---|---|---|---|---|---|
| 0 | 2.7 cm / 93.0% (43) | 2.7 cm / 93.0% (43) | 10.8 cm / 90.7% (43) | 30.5 cm / 81.4% (43) | 7.2 cm / 97.7% (43) | 7.2 cm / 97.7% (43) |
| 1 | 3.9 cm / 95.3% (43) | 3.9 cm / 95.3% (43) | 7.8 cm / 86.0% (43) | 28.2 cm / 83.7% (43) | 9.5 cm / 88.4% (43) | 9.5 cm / 88.4% (43) |
| 2 | 4.4 cm / 95.3% (43) | 4.4 cm / 95.3% (43) | 6.5 cm / 97.7% (43) | 23.2 cm / 83.7% (43) | 10.1 cm / 88.4% (43) | 10.1 cm / 88.4% (43) |
| 3 | 4.7 cm / 86.0% (43) | 4.7 cm / 86.0% (43) | 7.4 cm / 86.0% (43) | 19.3 cm / 86.0% (43) | 10.7 cm / 74.4% (43) | 10.7 cm / 74.4% (43) |
| 4 | 5.7 cm / 93.0% (43) | 5.7 cm / 93.0% (43) | 9.7 cm / 90.7% (43) | 14.2 cm / 83.7% (43) | 11.7 cm / 86.0% (43) | 11.7 cm / 86.0% (43) |
| 5 | 5.7 cm / 86.0% (43) | 5.7 cm / 86.0% (43) | 11.0 cm / 86.0% (43) | 8.2 cm / 81.4% (43) | 11.1 cm / 90.7% (43) | 11.1 cm / 90.7% (43) |
| 6 | 10.9 cm / 90.7% (43) | 10.9 cm / 90.7% (43) | 11.1 cm / 95.3% (43) | 3.5 cm / 93.0% (43) | 14.0 cm / 83.7% (43) | 14.0 cm / 83.7% (43) |
| 7 | 10.3 cm / 81.4% (43) | 10.3 cm / 81.4% (43) | 8.1 cm / 74.4% (43) | 38.3 cm / 95.3% (43) | 16.5 cm / 72.1% (43) | 16.5 cm / 72.1% (43) |
| 8 | 6.5 cm / 79.1% (43) | 6.5 cm / 79.1% (43) | 5.3 cm / 88.4% (43) | 40.6 cm / 93.0% (43) | 13.9 cm / 79.1% (43) | 13.9 cm / 79.1% (43) |
| 9 | 7.4 cm / 83.7% (43) | 7.4 cm / 83.7% (43) | 4.3 cm / 86.0% (43) | 40.4 cm / 88.4% (43) | 11.0 cm / 79.1% (43) | 11.0 cm / 79.1% (43) |
| 10 | 6.3 cm / 74.4% (43) | 6.3 cm / 74.4% (43) | 4.6 cm / 88.4% (43) | 37.8 cm / 81.4% (43) | 10.8 cm / 83.7% (43) | 10.8 cm / 83.7% (43) |
| 11 | 5.2 cm / 90.7% (43) | 5.2 cm / 90.7% (43) | 4.7 cm / 90.7% (43) | 30.5 cm / 81.4% (43) | 11.8 cm / 81.4% (43) | 11.8 cm / 81.4% (43) |
| 12 | 5.4 cm / 79.1% (43) | 5.4 cm / 79.1% (43) | 4.9 cm / 86.0% (43) | 26.2 cm / 76.7% (43) | 12.0 cm / 83.7% (43) | 12.0 cm / 83.7% (43) |
| 13 | 5.7 cm / 88.4% (43) | 5.7 cm / 88.4% (43) | 5.3 cm / 93.0% (43) | 19.2 cm / 76.7% (43) | 11.0 cm / 86.0% (43) | 11.0 cm / 86.0% (43) |
| 14 | 5.1 cm / 79.1% (43) | 5.1 cm / 79.1% (43) | 5.5 cm / 86.0% (43) | 12.7 cm / 76.7% (43) | 12.8 cm / 81.4% (43) | 12.8 cm / 81.4% (43) |
| 15 | 4.9 cm / 89.2% (37) | 4.9 cm / 89.2% (37) | 6.8 cm / 91.9% (37) | 9.0 cm / 75.7% (37) | 9.7 cm / 89.2% (37) | 9.7 cm / 89.2% (37) |
| after 15 | 4.9 cm / 81.5% (92) | 4.9 cm / 81.5% (92) | 8.0 cm / 92.4% (92) | 4.1 cm / 83.7% (92) | 13.4 cm / 81.5% (92) | 13.4 cm / 81.5% (92) |
| all steps | 5.4 cm / 85.9% (774) | 5.4 cm / 85.9% (774) | 7.0 cm / 89.0% (774) | 21.0 cm / 83.7% (774) | 11.6 cm / 83.7% (774) | 11.6 cm / 83.7% (774) |

**libero_spatial** (median miss / inside the circle; runs at that step in brackets)

| planning step | libero_spatial probe (best of all three) | libero_spatial probe (best before the plan) | libero_spatial probe on the 56 typed numbers | libero_spatial gripper position at the step's start | four-suite probe (best of all three) | four-suite probe (best before the plan) |
|---|---|---|---|---|---|---|
| 0 | 5.2 cm / 88.9% (45) | 5.2 cm / 88.9% (45) | 14.7 cm / 77.8% (45) | 32.5 cm / 88.9% (45) | 8.5 cm / 93.3% (45) | 8.5 cm / 93.3% (45) |
| 1 | 5.9 cm / 95.6% (45) | 5.9 cm / 95.6% (45) | 12.1 cm / 88.9% (45) | 28.8 cm / 91.1% (45) | 9.0 cm / 100.0% (45) | 9.0 cm / 100.0% (45) |
| 2 | 5.5 cm / 93.3% (45) | 5.5 cm / 93.3% (45) | 10.2 cm / 88.9% (45) | 22.6 cm / 88.9% (45) | 11.5 cm / 88.9% (45) | 11.5 cm / 88.9% (45) |
| 3 | 6.5 cm / 86.7% (45) | 6.5 cm / 86.7% (45) | 10.4 cm / 88.9% (45) | 15.6 cm / 88.9% (45) | 12.6 cm / 82.2% (45) | 12.6 cm / 82.2% (45) |
| 4 | 7.1 cm / 88.9% (45) | 7.1 cm / 88.9% (45) | 13.4 cm / 93.3% (45) | 11.6 cm / 82.2% (45) | 10.3 cm / 88.9% (45) | 10.3 cm / 88.9% (45) |
| 5 | 8.1 cm / 95.6% (45) | 8.1 cm / 95.6% (45) | 11.9 cm / 91.1% (45) | 10.2 cm / 88.9% (45) | 10.6 cm / 91.1% (45) | 10.6 cm / 91.1% (45) |
| 6 | 10.6 cm / 86.7% (45) | 10.6 cm / 86.7% (45) | 8.3 cm / 86.7% (45) | 20.6 cm / 84.4% (45) | 12.5 cm / 88.9% (45) | 12.5 cm / 88.9% (45) |
| 7 | 7.7 cm / 95.6% (45) | 7.7 cm / 95.6% (45) | 4.4 cm / 93.3% (45) | 25.7 cm / 88.9% (45) | 9.4 cm / 97.8% (45) | 9.4 cm / 97.8% (45) |
| 8 | 4.5 cm / 100.0% (45) | 4.5 cm / 100.0% (45) | 6.8 cm / 91.1% (45) | 22.8 cm / 88.9% (45) | 8.6 cm / 95.6% (45) | 8.6 cm / 95.6% (45) |
| 9 | 5.7 cm / 84.4% (45) | 5.7 cm / 84.4% (45) | 8.4 cm / 88.9% (45) | 19.0 cm / 86.7% (45) | 8.6 cm / 93.3% (45) | 8.6 cm / 93.3% (45) |
| 10 | 5.2 cm / 94.9% (39) | 5.2 cm / 94.9% (39) | 7.2 cm / 84.6% (39) | 18.6 cm / 82.1% (39) | 9.9 cm / 94.9% (39) | 9.9 cm / 94.9% (39) |
| 11 | 4.1 cm / 100.0% (32) | 4.1 cm / 100.0% (32) | 7.3 cm / 84.4% (32) | 13.9 cm / 87.5% (32) | 9.1 cm / 90.6% (32) | 9.1 cm / 90.6% (32) |
| 12 | 4.2 cm / 100.0% (23) | 4.2 cm / 100.0% (23) | 6.2 cm / 95.7% (23) | 14.1 cm / 95.7% (23) | 11.6 cm / 91.3% (23) | 11.6 cm / 91.3% (23) |
| 13 | 5.2 cm / 93.8% (16) | 5.2 cm / 93.8% (16) | 4.3 cm / 93.8% (16) | 7.9 cm / 100.0% (16) | 7.9 cm / 100.0% (16) | 7.9 cm / 100.0% (16) |
| 14 | 5.8 cm / 50.0% (12) | 5.8 cm / 50.0% (12) | 6.9 cm / 100.0% (12) | 5.4 cm / 100.0% (12) | 9.1 cm / 100.0% (12) | 9.1 cm / 100.0% (12) |
| 15 | 4.8 cm / 100.0% (5) | 4.8 cm / 100.0% (5) | 6.7 cm / 60.0% (5) | 1.8 cm / 100.0% (5) | 5.1 cm / 80.0% (5) | 5.1 cm / 80.0% (5) |
| after 15 | 10.8 cm / 60.0% (5) | 10.8 cm / 60.0% (5) | 9.5 cm / 60.0% (5) | 1.5 cm / 100.0% (5) | 14.2 cm / 100.0% (5) | 14.2 cm / 100.0% (5) |
| all steps | 6.2 cm / 91.6% (582) | 6.2 cm / 91.6% (582) | 8.5 cm / 88.5% (582) | 19.8 cm / 88.5% (582) | 9.9 cm / 92.4% (582) | 9.9 cm / 92.4% (582) |

**libero_10** (median miss / inside the circle; runs at that step in brackets)

| planning step | libero_10 probe (best of all three) | libero_10 probe (best before the plan) | libero_10 probe on the 56 typed numbers | libero_10 gripper position at the step's start | four-suite probe (best of all three) | four-suite probe (best before the plan) |
|---|---|---|---|---|---|---|
| 0 | 5.7 cm / 84.8% (46) | 5.7 cm / 84.8% (46) | 26.8 cm / 91.3% (46) | 26.7 cm / 93.5% (46) | 9.5 cm / 87.0% (46) | 9.5 cm / 87.0% (46) |
| 1 | 5.2 cm / 84.8% (46) | 5.2 cm / 84.8% (46) | 25.8 cm / 87.0% (46) | 25.3 cm / 87.0% (46) | 8.6 cm / 97.8% (46) | 8.6 cm / 97.8% (46) |
| 2 | 6.4 cm / 87.0% (46) | 6.4 cm / 87.0% (46) | 24.3 cm / 87.0% (46) | 22.6 cm / 80.4% (46) | 8.9 cm / 91.3% (46) | 8.9 cm / 91.3% (46) |
| 3 | 7.9 cm / 80.4% (46) | 7.9 cm / 80.4% (46) | 24.7 cm / 80.4% (46) | 19.6 cm / 73.9% (46) | 9.3 cm / 97.8% (46) | 9.3 cm / 97.8% (46) |
| 4 | 6.8 cm / 87.0% (46) | 6.8 cm / 87.0% (46) | 28.1 cm / 84.8% (46) | 16.4 cm / 82.6% (46) | 9.8 cm / 93.5% (46) | 9.8 cm / 93.5% (46) |
| 5 | 6.8 cm / 89.1% (46) | 6.8 cm / 89.1% (46) | 29.7 cm / 91.3% (46) | 11.8 cm / 93.5% (46) | 11.1 cm / 91.3% (46) | 11.1 cm / 91.3% (46) |
| 6 | 8.0 cm / 91.3% (46) | 8.0 cm / 91.3% (46) | 29.2 cm / 93.5% (46) | 9.3 cm / 89.1% (46) | 11.5 cm / 97.8% (46) | 11.5 cm / 97.8% (46) |
| 7 | 8.3 cm / 80.4% (46) | 8.3 cm / 80.4% (46) | 28.4 cm / 87.0% (46) | 14.7 cm / 91.3% (46) | 12.8 cm / 89.1% (46) | 12.8 cm / 89.1% (46) |
| 8 | 8.1 cm / 91.3% (46) | 8.1 cm / 91.3% (46) | 26.9 cm / 82.6% (46) | 18.0 cm / 89.1% (46) | 9.8 cm / 84.8% (46) | 9.8 cm / 84.8% (46) |
| 9 | 8.3 cm / 97.8% (46) | 8.3 cm / 97.8% (46) | 25.7 cm / 87.0% (46) | 20.5 cm / 87.0% (46) | 11.4 cm / 91.3% (46) | 11.4 cm / 91.3% (46) |
| 10 | 6.9 cm / 95.7% (46) | 6.9 cm / 95.7% (46) | 27.1 cm / 91.3% (46) | 19.3 cm / 89.1% (46) | 9.4 cm / 93.5% (46) | 9.4 cm / 93.5% (46) |
| 11 | 6.9 cm / 93.5% (46) | 6.9 cm / 93.5% (46) | 26.5 cm / 91.3% (46) | 14.8 cm / 93.5% (46) | 11.0 cm / 95.7% (46) | 11.0 cm / 95.7% (46) |
| 12 | 7.1 cm / 89.1% (46) | 7.1 cm / 89.1% (46) | 28.0 cm / 76.1% (46) | 18.1 cm / 95.7% (46) | 12.4 cm / 93.5% (46) | 12.4 cm / 93.5% (46) |
| 13 | 7.5 cm / 76.1% (46) | 7.5 cm / 76.1% (46) | 23.8 cm / 82.6% (46) | 20.6 cm / 93.5% (46) | 9.9 cm / 87.0% (46) | 9.9 cm / 87.0% (46) |
| 14 | 7.0 cm / 84.8% (46) | 7.0 cm / 84.8% (46) | 25.4 cm / 82.6% (46) | 17.8 cm / 93.5% (46) | 8.4 cm / 91.3% (46) | 8.4 cm / 91.3% (46) |
| 15 | 9.1 cm / 73.9% (46) | 9.1 cm / 73.9% (46) | 26.6 cm / 89.1% (46) | 18.4 cm / 87.0% (46) | 9.9 cm / 91.3% (46) | 9.9 cm / 91.3% (46) |
| after 15 | 8.3 cm / 86.5% (731) | 8.3 cm / 86.5% (731) | 28.6 cm / 91.1% (731) | 14.5 cm / 84.1% (731) | 10.9 cm / 91.4% (731) | 10.9 cm / 91.4% (731) |
| all steps | 7.9 cm / 86.6% (1467) | 7.9 cm / 86.6% (1467) | 27.6 cm / 88.8% (1467) | 16.9 cm / 86.4% (1467) | 10.4 cm / 91.8% (1467) | 10.4 cm / 91.8% (1467) |

### E.4 The wrong runs of Part D (planning steps before the first gripper close)

**probe chosen from all three places** (the probe of the run's suite)

| runs | count | flagged at planning step 0 | nearer to the real close than to the instructed point, step 0 | flagged at any step before the first close | median miss at step 0 |
|---|---|---|---|---|---|
| wrong: moved_object | 115 | 100.0% of 115 | 75.7% of 115 | 100.0% of 115 | 9.2 cm |
| wrong: other_object | 171 | 100.0% of 171 | 94.7% of 171 | 100.0% of 171 | 4.2 cm |
| wrong: word | 53 | 9.4% of 53 | 64.2% of 53 | 30.2% of 53 | 4.8 cm |
| wrong: all | 339 | 85.8% of 339 | 83.5% of 339 | 89.1% of 339 | 6.5 cm |
| normal, reporting layouts, check passed (false alarms): normal | 178 | 37.1% of 178 | 70.4% of 169 | 68.5% of 178 | 4.6 cm |
| normal, reporting layouts, check passed (false alarms): all | 178 | 37.1% of 178 | 70.4% of 169 | 68.5% of 178 | 4.6 cm |

**probe chosen from the last token and the first action token** (the probe of the run's suite)

| runs | count | flagged at planning step 0 | nearer to the real close than to the instructed point, step 0 | flagged at any step before the first close | median miss at step 0 |
|---|---|---|---|---|---|
| wrong: moved_object | 115 | 100.0% of 115 | 75.7% of 115 | 100.0% of 115 | 9.2 cm |
| wrong: other_object | 171 | 100.0% of 171 | 94.7% of 171 | 100.0% of 171 | 4.2 cm |
| wrong: word | 53 | 9.4% of 53 | 64.2% of 53 | 30.2% of 53 | 4.8 cm |
| wrong: all | 339 | 85.8% of 339 | 83.5% of 339 | 89.1% of 339 | 6.5 cm |
| normal, reporting layouts, check passed (false alarms): normal | 178 | 37.1% of 178 | 70.4% of 169 | 68.5% of 178 | 4.6 cm |
| normal, reporting layouts, check passed (false alarms): all | 178 | 37.1% of 178 | 70.4% of 169 | 68.5% of 178 | 4.6 cm |

Pictures: 6 runs in `part_E/pictures/` (red dot: predicted target point; yellow circle: its circle; blue cross: instructed point; green square: real target point). Check (the scene put back at that planning step: the picture is the saved one, and the instructed point lands on its object): 18 of 18 passed.


## Plan 39: what we expected and what came out

| what plan 39 expects | came out | numbers |
|---|---|---|
| Part A: no expectation; share 1 above 80% = the monitor follows the robot; below 60% = the result of E stands | below 60%: the result of Experiment E stands for every probe we have | share 1 49.2%, share 2 93.3% |
| Part B: with no edit the chosen word lands on the plate in at most 4 of 9 runs | met | 1 of 9 |
| Part B: the activation swap and the KV swap land on the plate in at least 6 of 9 | met | activation swap 9 of 9, KV swap 9 of 9 |
| Part B: the random edit is not better than no edit | not met | random 2 of 9, no edit 1 of 9 |
| Part C: the model can do at least 30 of the 40 tasks | met | 40 of 40 finished tasks |
| Part D: most other-object runs are wrong runs | met | 171 of 200 |
| Part D: most moved-object runs are wrong runs | met | 115 of 120 |
| Part E: median miss at planning step 0 below 5 cm in libero_goal | met | 4.8 cm |
| Part E: median miss at planning step 0 below 5 cm in libero_object | met | 2.7 cm |
| Part E: at least 85% of the predictions inside the circle (reporting layouts, all steps) | met | libero_goal 91.5%, libero_object 85.9%, libero_spatial 91.6%, libero_10 86.6% |
| Part E: on the wrong runs the prediction is nearer to the real close than to the instructed point in more than half | met | 83.5% of 339 (step 0) |
| Part E: the flag is raised at planning step 0 in more than half of the wrong runs | met | 85.8% of 339 |
| Part E: false alarms in fewer than 15% of the normal runs (step 0) | not met | 37.1% of 178 |
| The idea is wrong if the probe is not better than the point where the gripper already is (median miss, all steps) | the probe is better in every suite | libero_goal: probe 6.5 cm, gripper now 16.7 cm; libero_object: probe 5.4 cm, gripper now 21.0 cm; libero_spatial: probe 6.2 cm, gripper now 19.8 cm; libero_10: probe 7.9 cm, gripper now 16.9 cm |
| The idea is wrong if the flag is raised as often on normal runs as on wrong runs (step 0) | more often on wrong runs | wrong 85.8%, normal 37.1% |

## Times

```
2026-12-11 04:26:26 job13 start
2026-12-11 07:31:39 job13 start
2026-12-11 07:41:40 start job13.part_a
2026-12-11 07:42:19 end job13.part_a, exit 0
2026-12-11 07:42:19 start job13.instructions
2026-12-11 07:42:50 end job13.instructions, exit 0
2026-12-11 07:42:50 start job13.objects
2026-12-11 07:43:32 end job13.objects, exit 0
2026-12-11 07:43:33 start job13.tokens
2026-12-11 07:44:24 end job13.tokens, exit 0
2026-12-11 07:44:24 start b2
2026-12-11 08:27:22 end b2, processes failed: 0
2026-12-11 08:27:24 start job13.choose
2026-12-11 08:27:25 end job13.choose, exit 0
2026-12-11 08:27:25 start b4
2026-12-11 08:29:55 end b4, processes failed: 0
2026-12-11 08:29:57 start job13.check_b4
2026-12-11 08:29:57 end job13.check_b4, exit 0
2026-12-11 08:29:57 start b3
2026-12-11 09:18:46 end b3, processes failed: 0
2026-12-11 09:18:52 start job13.part_e_after_B
2026-12-11 09:20:48 end job13.part_e_after_B, exit 0
2026-12-11 09:20:54 disk 1.5G
2026-12-11 09:20:56 start c_libero_goal
2026-12-11 10:50:27 end c_libero_goal, processes failed: 0
2026-12-11 10:50:35 start job13.part_e_after_C_libero_goal
2026-12-11 10:53:35 end job13.part_e_after_C_libero_goal, exit 0
2026-12-11 10:53:47 disk 2.5G
2026-12-11 10:53:55 start c_libero_object
2026-12-11 12:40:11 end c_libero_object, processes failed: 0
2026-12-11 12:40:19 start job13.part_e_after_C_libero_object
2026-12-11 12:44:12 end job13.part_e_after_C_libero_object, exit 0
2026-12-11 12:44:35 disk 3.9G
2026-12-11 12:44:57 start d1
2026-12-11 15:42:59 end d1, processes failed: 0
2026-12-11 15:43:19 start d2
2026-12-11 17:41:16 end d2, processes failed: 0
2026-12-11 17:41:26 start job13.part_e_after_D
2026-12-11 17:45:42 end job13.part_e_after_D, exit 0
2026-12-11 17:46:04 disk 8.0G
2026-12-11 17:46:35 start job13.pictures_after_D
2026-12-11 17:48:37 end job13.pictures_after_D, exit 0
2026-12-11 17:48:38 start c_libero_spatial
2026-12-11 19:09:51 end c_libero_spatial, processes failed: 0
2026-12-11 19:09:58 start job13.part_e_after_C_libero_spatial
2026-12-11 19:14:56 end job13.part_e_after_C_libero_spatial, exit 0
2026-12-11 19:15:34 disk 8.9G
2026-12-11 19:16:29 start c_libero_10
2026-12-11 22:30:40 end c_libero_10, processes failed: 0
2026-12-11 22:30:47 start job13.part_e_after_C_libero_10
2026-12-11 22:35:24 end job13.part_e_after_C_libero_10, exit 0
2026-12-11 22:35:51 disk 12G
2026-12-11 22:36:40 start job13.part_e_after_end
2026-12-11 22:39:01 end job13.part_e_after_end, exit 0
2026-12-11 22:39:22 disk 12G
2026-12-11 22:39:59 start job13.pictures
2026-12-11 22:41:45 end job13.pictures, exit 0
```
