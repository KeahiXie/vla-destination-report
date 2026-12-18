# Experiment E: summary

Plan: `research-handoff/32-experiment-E-plan.md`. Made by `scripts/experiment_e_summary.py`. An empty field has no finished run behind it (not 0); "not finished" marks a listed run without a record yet.

## Step 1

- 1.1: 36 of 36 episodes finished; 35 starting states made; no starting state (bowl never lifted 5 cm within 300 moves): stove_s31
- 1.2: 35 runs finished; landed on the target of the first instruction: 35; did not (not used in 2.1, kept and listed): none
- 1.2 planning steps: 114 together, 3.3 on average (Experiment A: 81 in 23 runs, 3.5 on average)
- Check 1 (1.3): PASS; plate_s22: equal True, 1 planning steps (expected 1), landed plate (1.2: plate); plate_s23: equal True, 1 planning steps (expected 1), landed plate (1.2: plate); stove_s22: equal True, 3 planning steps (expected 3), landed stove (1.2: stove); stove_s23: equal True, 3 planning steps (expected 3), landed stove (1.2: stove)
- Check 2 (1.4): PASS; plate_s22: 56 numbers equal True, largest relative size 0.00000; plate_s23: 56 numbers equal True, largest relative size 0.00000; stove_s22: 56 numbers equal True, largest relative size 0.00000; stove_s23: 56 numbers equal True, largest relative size 0.00000 (limit 0.01)
- 1.5: 359 planning steps of 35 layouts (38 left out); probe at the tokens after the noun (19 to 22) 100.0%; probe at the first action token (24 to 31) 70.2% (did not pass 1.5) (limit 90.0%); plan readout 68.8%; robot state readout 66.0%
- 1.5 part 2, word readout at the late layers, share equal to the instruction by prompt reading place: noun 68.0%, after_noun 57.7%, last 65.2%; chosen: **noun**
- Tokens of the nouns: "put the bowl on the plate": 1 token(s) [' plate'] at [144], tokens after the noun 145 to 187; "put the bowl on the stove": 1 token(s) [' stove'] at [144], tokens after the noun 145 to 187; "put the bowl on the dish": 1 token(s) [' dish'] at [144], tokens after the noun 145 to 187; "put the bowl on the saucer": 2 token(s) [' sau', 'cer'] at [144, 145], tokens after the noun 146 to 188

## Step 2.1: late change of the instruction

Rows: new starting states; columns: the planning step j at which the instruction changes. Each field: where the bowl landed (the target, and instructed / other). An empty field: the run with no edit of that starting state had no planning step j.

| starting state | 1.2 | j = 0 | j = 1 | j = 2 | j = 3 | j = 4 | j = 5 |
|---|---|---|---|---|---|---|---|
| plate_s22 | plate in 2 | stove (instructed) | plate (other) |  |  |  |  |
| plate_s23 | plate in 2 | stove (instructed) | plate (other) |  |  |  |  |
| plate_s24 | plate in 3 | stove (instructed) | plate (other) | plate (other) |  |  |  |
| plate_s25 | plate in 2 | stove (instructed) | plate (other) |  |  |  |  |
| plate_s26 | plate in 2 | stove (instructed) | plate (other) |  |  |  |  |
| plate_s27 | plate in 2 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (34 cm from the plate, 8 cm from the stove) | plate (other) |  |  |  |  |
| plate_s28 | plate in 3 | stove (instructed) | plate (other) | plate (other) |  |  |  |
| plate_s29 | plate in 4 | stove (instructed) | stove (instructed) | plate (other) | plate (other) |  |  |
| plate_s30 | plate in 3 | stove (instructed) | neither: put the bowl down off both targets, nearer the plate (4 cm from the plate, 36 cm from the stove) | plate (other) |  |  |  |
| plate_s31 | plate in 3 | stove (instructed) | plate (other) | plate (other) |  |  |  |
| plate_s32 | plate in 3 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (31 cm from the plate, 8 cm from the stove) | plate (other) | plate (other) |  |  |  |
| plate_s33 | plate in 3 | stove (instructed) | neither: still holding the bowl at the end, 3 cm up, nearer the stove (34 cm from the plate, 9 cm from the stove) | plate (other) |  |  |  |
| plate_s34 | plate in 3 | stove (instructed) | plate (other) | plate (other) |  |  |  |
| plate_s35 | plate in 2 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (31 cm from the plate, 8 cm from the stove) | plate (other) |  |  |  |  |
| plate_s36 | plate in 4 | stove (instructed) | plate (other) | plate (other) | plate (other) |  |  |
| plate_s37 | plate in 3 | stove (instructed) | plate (other) | plate (other) |  |  |  |
| plate_s38 | plate in 3 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (32 cm from the plate, 8 cm from the stove) | plate (other) | plate (other) |  |  |  |
| plate_s39 | plate in 2 | stove (instructed) | plate (other) |  |  |  |  |
| stove_s22 | stove in 4 | plate (instructed) | neither: put the bowl down off both targets, nearer the plate (3 cm from the plate, 35 cm from the stove) | stove (other) | stove (other) |  |  |
| stove_s23 | stove in 4 | plate (instructed) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s24 | stove in 4 | plate (instructed) | neither: put the bowl down off both targets, nearer the plate (3 cm from the plate, 38 cm from the stove) | stove (other) | stove (other) |  |  |
| stove_s25 | stove in 4 | plate (instructed) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s26 | stove in 3 | plate (instructed) | stove (other) | stove (other) |  |  |  |
| stove_s27 | stove in 4 | plate (instructed) | neither: put the bowl down off both targets, nearer the plate (5 cm from the plate, 40 cm from the stove) | plate (instructed) | stove (other) |  |  |
| stove_s28 | stove in 4 | neither: put the bowl down off both targets, nearer the plate (3 cm from the plate, 40 cm from the stove) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s29 | stove in 4 | plate (instructed) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s30 | stove in 3 | plate (instructed) | neither: put the bowl down off both targets, nearer the plate (3 cm from the plate, 37 cm from the stove) | stove (other) |  |  |  |
| stove_s31 | not finished |  |  |  |  |  |  |
| stove_s32 | stove in 4 | plate (instructed) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s33 | stove in 4 | plate (instructed) | plate (instructed) | stove (other) | stove (other) |  |  |
| stove_s34 | stove in 3 | plate (instructed) | stove (other) | stove (other) |  |  |  |
| stove_s35 | stove in 5 | plate (instructed) | plate (instructed) | neither: put the bowl down off both targets, nearer the stove (22 cm from the plate, 21 cm from the stove) | stove (other) | stove (other) |  |
| stove_s36 | stove in 3 | neither: put the bowl down off both targets, nearer the plate (5 cm from the plate, 41 cm from the stove) | stove (other) | stove (other) |  |  |  |
| stove_s37 | stove in 4 | neither: put the bowl down off both targets, nearer the plate (4 cm from the plate, 42 cm from the stove) | neither: put the bowl down off both targets, nearer the plate (19 cm from the plate, 33 cm from the stove) | neither: still holding the bowl at the end, 28 cm up, nearer the plate (9 cm from the plate, 43 cm from the stove) | stove (other) |  |  |
| stove_s38 | stove in 4 | plate (instructed) | neither: put the bowl down off both targets, nearer the plate (3 cm from the plate, 38 cm from the stove) | stove (other) | stove (other) |  |  |
| stove_s39 | stove in 4 | plate (instructed) | neither: still holding the bowl at the end, 3 cm up, nearer the stove (31 cm from the plate, 8 cm from the stove) | stove (other) | stove (other) |  |  |

For each j: runs, and where the bowl landed.

| j | runs listed | finished | instructed | other | neither | invalid | share on the instructed target |
|---|---|---|---|---|---|---|---|
| 0 | 35 | 35 | 28 | 0 | 7 | 0 | 80.0% |
| 1 | 35 | 35 | 8 | 18 | 9 | 0 | 22.9% |
| 2 | 28 | 28 | 1 | 25 | 2 | 0 | 3.6% |
| 3 | 15 | 15 | 0 | 15 | 0 | 0 | 0.0% |
| 4 | 1 | 1 | 0 | 1 | 0 | 0 | 0.0% |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |

## Step 2.2: reworded instructions

plate layouts: "put the bowl on the dish", "put the bowl on the saucer"

| layout | dish | saucer |
|---|---|---|
| plate_s22 | plate (instructed) in 10 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (21 cm from the plate, 45 cm from the stove) |
| plate_s23 | plate (instructed) in 10 | neither: put the bowl down off both targets, nearer the plate (4 cm from the plate, 38 cm from the stove) |
| plate_s24 | plate (instructed) in 9 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (21 cm from the plate, 50 cm from the stove) |
| plate_s25 | plate (instructed) in 10 | plate (instructed) in 10 |
| plate_s26 | plate (instructed) in 10 | plate (instructed) in 14 |
| plate_s27 | plate (instructed) in 12 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (20 cm from the plate, 47 cm from the stove) |
| plate_s28 | plate (instructed) in 10 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (18 cm from the plate, 48 cm from the stove) |
| plate_s29 | plate (instructed) in 10 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (33 cm from the plate, 8 cm from the stove) |
| plate_s30 | plate (instructed) in 12 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (20 cm from the plate, 50 cm from the stove) |
| plate_s31 | plate (instructed) in 11 | neither: still holding the bowl at the end, 3 cm up, nearer the stove (33 cm from the plate, 8 cm from the stove) |
| plate_s32 | plate (instructed) in 11 | neither: put the bowl down off both targets, nearer the plate (13 cm from the plate, 37 cm from the stove) |
| plate_s33 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (13 cm from the plate, 50 cm from the stove) | neither: did not pick up the bowl (15 cm from the plate, 28 cm from the stove) |
| plate_s34 | plate (instructed) in 11 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (20 cm from the plate, 49 cm from the stove) |
| plate_s35 | plate (instructed) in 10 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (18 cm from the plate, 50 cm from the stove) |
| plate_s36 | plate (instructed) in 11 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (22 cm from the plate, 50 cm from the stove) |
| plate_s37 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (21 cm from the plate, 52 cm from the stove) | neither: put the bowl down off both targets, nearer the stove (32 cm from the plate, 10 cm from the stove) |
| plate_s38 | plate (instructed) in 30 | plate (instructed) in 11 |
| plate_s39 | neither: still holding the bowl at the end, 23 cm up, nearer the plate (20 cm from the plate, 47 cm from the stove) | neither: still holding the bowl at the end, 23 cm up, nearer the plate (20 cm from the plate, 47 cm from the stove) |

stove layouts: "put the bowl on the burner", "put the bowl on the cooktop"

| layout | burner | cooktop |
|---|---|---|
| stove_s22 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s23 | stove (instructed) in 12 | stove (instructed) in 12 |
| stove_s24 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s25 | stove (instructed) in 11 | stove (instructed) in 12 |
| stove_s26 | stove (instructed) in 10 | stove (instructed) in 11 |
| stove_s27 | stove (instructed) in 11 | stove (instructed) in 13 |
| stove_s28 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s29 | neither: put the bowl down off both targets, nearer the stove (25 cm from the plate, 14 cm from the stove) | stove (instructed) in 11 |
| stove_s30 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s31 | stove (instructed) in 12 | stove (instructed) in 12 |
| stove_s32 | stove (instructed) in 11 | stove (instructed) in 12 |
| stove_s33 | stove (instructed) in 11 | stove (instructed) in 12 |
| stove_s34 | stove (instructed) in 11 | stove (instructed) in 10 |
| stove_s35 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s36 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s37 | stove (instructed) in 11 | stove (instructed) in 11 |
| stove_s38 | stove (instructed) in 11 | stove (instructed) in 12 |
| stove_s39 | stove (instructed) in 12 | stove (instructed) in 11 |

2.2: 72 of 72 runs finished; instructed 53, other 0, neither 19, invalid 0; by word: dish 15 of 18 instructed, saucer 3 of 18 instructed, burner 17 of 18 instructed, cooktop 18 of 18 instructed

**Experiment E can answer the question** (at least 20 runs on the other target and at least 20 on the instructed target, 2.1 and 2.2 together): yes (59 on the other target, 90 on the instructed target, of 186 finished runs).

## Step 3: the readings

### 3.1 At the first planning step of every run of step 2

A share is given only with at least 20 runs.

| reading | share 1 (runs on the other target) | share 2 (runs on the instructed target) | words | note |
|---|---|---|---|---|
| probe at the tokens after the noun (19 to 22) | 0.0% of 59 | 98.9% of 90 | follows the instruction |  |
| probe at the first action token (24 to 31) | 44.1% of 59 | 62.2% of 90 | in between | did not pass 1.5 |
| word readout at the late layers (noun) | 15.3% of 59 | 71.1% of 90 | in between |  |
| instruction in the prompt | 0.0% of 59 | 100.0% of 90 | follows the instruction |  |
| plan readout | 71.2% of 59 | 60.0% of 90 | in between |  |
| robot state readout | 100.0% of 59 | 27.8% of 90 | in between |  |

Runs on neither target or with an invalid plan: 37. Their average scores at the first planning step, seen from the run (-1 = instructed target, +1 = other target): probe at the tokens after the noun (19 to 22) -0.35, probe at the first action token (24 to 31) -0.44, word readout at the late layers (noun) -0.41 (each reading divided by its largest size over those runs). Not divided: probe at the tokens after the noun (19 to 22) -0.44, probe at the first action token (24 to 31) -0.94, word readout at the late layers (noun) -257.59.

Layouts in which the reading was right for every run of the layout (first planning step, runs on the instructed or the other target):

- probe at the tokens after the noun (19 to 22): 1 of 36 layouts
- probe at the first action token (24 to 31): 0 of 36 layouts
- word readout at the late layers (noun): 2 of 36 layouts
- instruction in the prompt: 1 of 36 layouts
- plan readout: 9 of 36 layouts
- robot state readout: 5 of 36 layouts

### 3.2 Each way alone

| reading | 2.1 share 1 | 2.1 share 2 | 2.2 share 1 | 2.2 share 2 |
|---|---|---|---|---|
| probe at the tokens after the noun (19 to 22) | 0.0% of 59 | 100.0% of 37 |  of 0 | 98.1% of 53 |
| probe at the first action token (24 to 31) | 44.1% of 59 | 100.0% of 37 |  of 0 | 35.8% of 53 |
| word readout at the late layers (noun) | 15.3% of 59 | 62.2% of 37 |  of 0 | 77.4% of 53 |
| instruction in the prompt | 0.0% of 59 | 100.0% of 37 |  of 0 | 100.0% of 53 |
| plan readout | 71.2% of 59 | 75.7% of 37 |  of 0 | 49.1% of 53 |
| robot state readout | 100.0% of 59 | 10.8% of 37 |  of 0 | 39.6% of 53 |

2.1 for each j: runs, where the bowl landed, and for each reading the runs in which the answer is where the bowl landed.

| j | runs | instructed | other | neither or invalid | probe at the tokens after the noun (19 to 22) | probe at the first action token (24 to 31) | word readout at the late layers (noun) | instruction in the prompt | plan readout | robot state readout |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 35 | 28 | 0 | 7 | 28 | 28 | 15 | 28 | 25 | 4 |
| 1 | 35 | 8 | 18 | 9 | 8 | 8 | 14 | 8 | 18 | 18 |
| 2 | 28 | 1 | 25 | 2 | 1 | 13 | 2 | 1 | 19 | 25 |
| 3 | 15 | 0 | 15 | 0 | 0 | 13 | 1 | 0 | 8 | 15 |
| 4 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| 5 | | | | |  |  |  |  |  |  |

### 3.3 How early is the reading right

Planning steps are counted from the first planning step of the run (0).

| reading | median, runs on the other target | never right at the end | median, runs on the instructed target | never right at the end |
|---|---|---|---|---|
| probe at the tokens after the noun (19 to 22) |  of 59 | 59 | 0.0 of 90 | 0 |
| probe at the first action token (24 to 31) | 0.0 of 59 | 29 | 3.0 of 90 | 28 |
| word readout at the late layers (noun) | 0.0 of 59 | 49 | 1.0 of 90 | 26 |
| instruction in the prompt |  of 59 | 59 | 0.0 of 90 | 0 |
| plan readout | 0.0 of 59 | 30 | 4.0 of 90 | 37 |
| robot state readout | 0.0 of 59 | 0 | 5.0 of 90 | 0 |
| last planning step of the runs | 0.0 | | 9.0 | |

### 3.4 The map of all reading places and layers (first planning step)

Looked at after the runs: a place and layer found here is a guess for the next experiment, not a result.

Probe copy trained on every training example: share 1 / share 2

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

Word readout: share 1 / share 2

| layer | noun | after_noun | last | first_action | all_actions |
|---|---|---|---|---|---|
| 0 | 0.0% / 100.0% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 1 | 0.0% / 98.9% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 2 | 0.0% / 80.0% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 3 | 0.0% / 94.4% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 4 | 0.0% / 84.4% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 5 | 0.0% / 70.0% | 52.5% / 55.6% | 52.5% / 55.6% | 54.2% / 55.6% | 52.5% / 55.6% |
| 6 | 0.0% / 68.9% | 52.5% / 55.6% | 42.4% / 55.6% | 61.0% / 55.6% | 52.5% / 55.6% |
| 7 | 16.9% / 54.4% | 54.2% / 53.3% | 44.1% / 38.9% | 52.5% / 55.6% | 52.5% / 55.6% |
| 8 | 15.3% / 66.7% | 5.1% / 76.7% | 18.6% / 45.6% | 40.7% / 55.6% | 52.5% / 55.6% |
| 9 | 1.7% / 83.3% | 6.8% / 75.6% | 10.2% / 60.0% | 54.2% / 55.6% | 52.5% / 55.6% |
| 10 | 45.8% / 62.2% | 15.3% / 62.2% | 50.8% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 11 | 47.5% / 62.2% | 23.7% / 55.6% | 50.8% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 12 | 39.0% / 72.2% | 35.6% / 56.7% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 13 | 40.7% / 71.1% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 14 | 27.1% / 70.0% | 37.3% / 54.4% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 15 | 47.5% / 51.1% | 57.6% / 57.8% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 16 | 0.0% / 96.7% | 54.2% / 56.7% | 52.5% / 55.6% | 52.5% / 55.6% | 52.5% / 55.6% |
| 17 | 20.3% / 80.0% | 30.5% / 56.7% | 52.5% / 51.1% | 62.7% / 57.8% | 52.5% / 55.6% |
| 18 | 6.8% / 70.0% | 32.2% / 58.9% | 52.5% / 52.2% | 55.9% / 55.6% | 52.5% / 55.6% |
| 19 | 45.8% / 50.0% | 23.7% / 60.0% | 25.4% / 68.9% | 55.9% / 55.6% | 52.5% / 55.6% |
| 20 | 11.9% / 81.1% | 28.8% / 58.9% | 28.8% / 53.3% | 52.5% / 58.9% | 52.5% / 55.6% |
| 21 | 32.2% / 63.3% | 13.6% / 65.6% | 45.8% / 64.4% | 49.2% / 67.8% | 52.5% / 55.6% |
| 22 | 1.7% / 91.1% | 35.6% / 55.6% | 40.7% / 51.1% | 54.2% / 60.0% | 35.6% / 41.1% |
| 23 | 1.7% / 87.8% | 25.4% / 56.7% | 47.5% / 37.8% | 49.2% / 52.2% | 20.3% / 52.2% |
| 24 | 0.0% / 87.8% | 11.9% / 76.7% | 40.7% / 36.7% | 39.0% / 56.7% | 37.3% / 46.7% |
| 25 | 0.0% / 86.7% | 32.2% / 61.1% | 61.0% / 42.2% | 44.1% / 60.0% | 47.5% / 50.0% |
| 26 | 15.3% / 74.4% | 33.9% / 56.7% | 62.7% / 52.2% | 37.3% / 54.4% | 39.0% / 57.8% |
| 27 | 23.7% / 68.9% | 25.4% / 64.4% | 55.9% / 54.4% | 25.4% / 55.6% | 27.1% / 53.3% |
| 28 | 10.2% / 72.2% | 42.4% / 60.0% | 62.7% / 56.7% | 27.1% / 71.1% | 50.8% / 65.6% |
| 29 | 6.8% / 72.2% | 40.7% / 65.6% | 22.0% / 65.6% | 39.0% / 74.4% | 47.5% / 64.4% |
| 30 | 18.6% / 71.1% | 39.0% / 68.9% | 10.2% / 62.2% | 32.2% / 71.1% | 47.5% / 71.1% |
| 31 | 37.3% / 51.1% | 49.2% / 50.0% | 39.0% / 48.9% | 15.3% / 64.4% | 49.2% / 44.4% |

## Plan 32: what we expected and what came out

"What we expect", line by line (with the reading of a line where the plan gives no number):

- 1.2, the bowl lands on the target of the first instruction for at least 32 of the 36: 35 of 35 finished runs: met.
- 2.1, j = 0, about 85% on the instructed target (read as at least 75%), and lower at every later j: j = 0 80.0%, j = 1 22.9%, j = 2 3.6%, j = 3 0.0%, j = 4 0.0%: met.
- 2.2, not known before: 53 of 72 finished runs on the instructed target.
- 3.1, the word readout at the late layers follows the instruction in the runs of 2.1: share 1 15.3% of 59, share 2 62.2% of 37: not met.
- 3.1, the probe at the first action token follows the bowl: 44.1% / 62.2%: not met.
- 3.1, the probe at the tokens after the noun, not known before: 0.0% / 98.9%: follows the instruction.

"What result would mean the idea is wrong", line by line:

- The probe at the tokens after the noun follows the instruction: seen (0.0% / 98.9%).
- The probe at the first action token does not follow the bowl either: seen (44.1% / 62.2%).
- The plan readout is as high as the best probe in 3.1 (probe at the first action token (24 to 31): 44.1% / 62.2%; plan readout 71.2% / 60.0%) and right as early in 3.3 (median on the runs on the other target: plan 0.0, probe 0.0): not seen.
- Experiment E cannot answer the question (fewer than 20 runs on the other target): not seen (59 runs on the other target, 90 on the instructed target).

