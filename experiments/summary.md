# CPU evaluation of the destination gate

Written by `python -m src.evaluate --config config/cpu.yaml --device cpu`. Every number is computed from the cache of job 13's saved runs.

## Task performance (the robot, no gate)

| suite | task check passed, all 20 layouts | reporting layouts |
|---|---|---|
| libero_goal | 178 of 200 | 44 of 50 |
| libero_object | 182 of 200 | 43 of 50 |
| libero_spatial | 184 of 200 | 45 of 50 |
| libero_10 | 178 of 200 | 46 of 50 |

Changed runs that went wrong: other_object 171 of 200, moved_object 115 of 120, word 53 of 63.

## Policy behavior (the gate)

| kind of run | episodes | act | defer | hand_off | repair |
|---|---|---|---|---|---|
| moved_object, went right | 5 | 0 | 3 | 2 | 0 |
| moved_object, went wrong | 115 | 0 | 1 | 114 | 0 |
| normal, did its task | 178 | 145 | 26 | 7 | 0 |
| normal, failed its own task | 22 | 11 | 9 | 2 | 0 |
| other_object, went right | 29 | 0 | 18 | 11 | 0 |
| other_object, went wrong | 171 | 0 | 5 | 166 | 0 |
| word, went right | 10 | 0 | 0 | 9 | 1 |
| word, went wrong | 53 | 0 | 0 | 36 | 17 |

False admissions:
- wrong-destination runs admitted (other object, moved object): 0 of 286
- unknown-word runs that went wrong, admitted: 0 of 53
- outside the claim: normal runs that failed their own task, admitted: 11 of 22

Unnecessary deferrals:
- normal runs that did their task, not admitted: 33 of 178
- of these: defer (checkers disagree): 26 of 178
- of these: hand_off (both flag): 7 of 178
- changed runs in which the robot did what was asked, not admitted: 34 of 34
- unknown-word runs that reached the plate anyway, not admitted: 10 of 10

## Simpler gates on the same runs

| gate | wrong-destination runs admitted | normal runs not admitted | changed runs that went right, not admitted |
|---|---|---|---|
| always act (no gate) | 286 of 286 | 0 of 178 | 0 of 34 |
| probe flag only | 0 of 286 | 13 of 178 | 33 of 34 |
| typed-plan flag only | 6 of 286 | 27 of 178 | 14 of 34 |
| both must pass (the gate) | 0 of 286 | 33 of 178 | 34 of 34 |

## Injected faults (on the normal runs that did their task)

With no fault, 33 of 178 of these runs are not admitted.

| fault | episodes | not admitted | act | defer | hand_off |
|---|---|---|---|---|---|
| missing_probe | 178 | 178 of 178 | 0 | 178 | 0 |
| nan_probe | 178 | 178 of 178 | 0 | 178 | 0 |
| missing_plan | 178 | 178 of 178 | 0 | 178 | 0 |
| truncated_plan | 178 | 178 of 178 | 0 | 178 | 0 |
| out_of_range_plan | 178 | 178 of 178 | 0 | 178 | 0 |
| garbled_plan | 178 | 178 of 178 | 0 | 178 | 0 |
| missing_scene | 178 | 178 of 178 | 0 | 178 | 0 |
| stale_plan | 178 | 79 of 178 | 99 | 70 | 9 |
| probe_shift_2cm | 178 | 48 of 178 | 130 | 40 | 8 |
| probe_shift_5cm | 178 | 111 of 178 | 67 | 90 | 21 |
| probe_shift_10cm | 178 | 154 of 178 | 24 | 129 | 25 |

## Repair

- layouts 31-39 (word not chosen on these): repairs attempted 9; bowl on the plate in the saved patched run 9 of 9; bowl on the plate with no edit (the same runs) 1 of 9
- layouts 22-30 (word chosen on these): repairs attempted 9; bowl on the plate in the saved patched run 8 of 9; bowl on the plate with no edit (the same runs) 0 of 9
- unknown-word runs handed off (no replacement word supplied): 45

## The flag rule, chosen on half the runs

Chosen on even layouts: point = corrected, circle share = 0.95.
Scored on odd layouts: {"wrong runs": 141, "normal runs": 109, "probe: wrong runs missed": 0, "probe: false alarms": 5, "typed: wrong runs missed": 4, "typed: false alarms": 5, "gate: wrong runs admitted": 0, "gate: normal runs not admitted": 9, "gate: balanced error": 0.0413}

## Runtime

1.682 s wall, peak memory 122.4 MB, 2541 episodes, CPU only.
