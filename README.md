# vla-destination-report

Code and cached data for the ECE 532 final report *"Where Is the Robot Going? Reading, Steering and Monitoring a Robot
Policy's Destination From Inside the Model"* (Keahi Xie, Rutgers ECE, December 2026). The model is VLA-0-Smol (0.5B) on
LIBERO. Everything here runs on a CPU from caches of saved GPU runs: no GPU, no model, no simulator, and no network
after setup.

| report | what reproduces it | how |
|---|---|---|
| Section 3, the finding (where the destination can be changed, KV layers 20 to 23, readable part 0 of 55, the unknown-word fix), and the data behind Figures 1 to 3 | `python -m scripts.findings_check` | recounts the numbers from 23,808 saved simulator runs, compares each with the report, and writes each figure's data to `experiments/figures/*.csv` |
| Section 3.1, one token at a time; Table 2 row 6 (late instruction change: 0 of 59, and 49% for the probe that was best on swap runs); Section 4.1, 722 of 800 normal runs | the same command | checked from saved result files in this repository: `evidence/experiment_AB/main/summary/a_offline_cells.csv` (GPU job 5), `evidence/experiment_E/main/summary/summary.md` (GPU job 9) and `evidence/experiment_H/job13/summary/summary.md` (GPU job 13), each sha256-checked, and from the job 13 cache |
| Section 4, the monitor (gate, receipts, failure injection, repair) | `src.run`, `src.evaluate`, the validator | replays 2,541 decisions on the saved runs of GPU job 13 |
| Table 3, rows marked † (the lookup) | `python -m scripts.lookup_check` | post hoc, from the same cache |
| Table 2, rows 2, 4 and 5 | not recomputed | saved results of CPU SLURM jobs, in `evidence/experiment_H/checks_after_job13/{probe_v2,word_flag}/` |

The robot runs themselves were made once on a GPU (Rutgers Amarel, one L40S) and are not repeated here; see
"Where the saved runs come from" below.

## Reproduce (CPU only, a few seconds)

```bash
python3.10 -m venv .venv && source .venv/bin/activate          # Python 3.10 or 3.11
pip install --require-hashes -r requirements.lock              # the only step that uses the network

pytest -q
python -m src.run --config config/smoke.yaml --device cpu
python -m src.evaluate --config config/cpu.yaml --device cpu
python -m utilities.verification.validate --strict experiments/receipt.json
python -m scripts.lookup_check --config config/cpu.yaml
python -m scripts.findings_check --config config/cpu.yaml
```

Also useful:

```bash
python -m utilities.verification.validate --strict experiments/receipt_fail_closed.json
python -m src.replay experiments/trace_cpu.jsonl               # decide all 2,541 episodes again, compare line by line
```

Checked on a fresh clone with Python 3.11: 39 tests pass; the evaluator takes about 2 seconds and about 125 MB; two
evaluations write byte-identical `receipt.json` and `trace_cpu.jsonl`; `findings_check` passes 46 of 46 checks against
the report. The exact numbers of the last run are in `experiments/` (`metrics.json`, `summary.md`, `compute.json`,
`findings.md`).

## Where the saved runs come from

| cache | built by | from | GPU jobs |
|---|---|---|---|
| `data/cache/findings_runs.jsonl.gz` (0.5 MB, 23,808 runs) | `scripts/build_findings_cache.py` | one `record.json` per simulator run: where the bowl landed, the edit, layers, positions | jobs 2 to 8 (Experiments A, B, C; 20 starting states), job 11 (35 new starting states), job 13 Part B (the unknown word) |
| `data/cache/job13_cache.json.gz` (2.9 MB, 1,250 runs) | `scripts/build_cache.py` | job 13's run records, probe predictions and Part B checks | job 13 (Amarel SLURM 65069176, one L40S, 15 h) |

Each cache is checked against the SHA-256 in its manifest (`FINDINGS_MANIFEST.json`, `MANIFEST.json`) before use, and
each manifest also records a hash of every source file, so anyone with the original evidence folder can rebuild the
caches and compare. The full evidence (run records, simulator states, saved activations, videos; about 5 GB) is kept by
the author and is not in this repository.

## What the system is

The model types its next 8 moves as 56 numbers (one *planning step*). Before the arm moves, the gate asks one question:
**will the next grasp be at the object the instruction names?**

Evidence, four sources, all saved by GPU job 13 and packed into `data/cache/job13_cache.json.gz`:

| source | modality | what it is |
|---|---|---|
| instruction | language | the sentence given to the robot |
| scene | simulator state | where the named object is (stands in for an object detector) |
| probe | internal activations | a ridge probe's prediction of the grasp point, read from one layer |
| plan | action tokens | the 56 numbers the model typed |

Claims, checkers and the gate (`src/monitor/gate.py`):

| claim | type, risk | required checkers |
|---|---|---|
| every word of the instruction is known | protocol, medium | word list of the 40 training instructions (deterministic) |
| the next grasp is at the named object | geometric, high | input contract (protocol), word list, **probe flag** (statistical), **typed-plan flag** (statistical) |
| patching in the replacement word takes the bowl to the plate | interventional, critical | a person supplied the word (human review), a saved patched run exists (deterministic), self-patch identity invariant (deterministic) |

The two destination checkers read different evidence: the probe reads activations before the plan is typed, the
typed-plan checker reads only the output numbers. Policy, fail closed:

| situation | outcome |
|---|---|
| evidence missing or malformed | defer |
| unknown word, all three repair obligations met | repair |
| unknown word, otherwise | hand_off |
| known words but not a training sentence | defer |
| both destination checkers pass | act |
| both fail | hand_off |
| they disagree | defer |

## What a run writes

| file | what it is |
|---|---|
| `experiments/receipt.json` | receipt in the course format: 12 showcase episodes in full (observations, claims, obligations, checker results, warrants, gates) and the summary of the run |
| `experiments/receipt_fail_closed.json` | the episodes in which a required checker could not run (missing or malformed evidence); it holds no "act". The course validator reads one receipt as one gated session, so these are a session of their own |
| `experiments/trace_smoke.jsonl`, `trace_cpu.jsonl` | one line per decision; `src/replay.py` checks them |
| `experiments/metrics.json`, `summary.md` | the evaluation: task performance apart from policy behavior, false admissions, unnecessary deferrals, checker coverage, failure detection, repair success, the split-half check of the flag rule |
| `experiments/compute.json` | wall time, peak memory, threads, device of each run |

## Results in short (from `experiments/summary.md`)

- No wrong-destination run is admitted (0 of 286). 33 of 178 normal runs that did their task are not admitted.
- The probe flag alone does as well on the wrong runs (0 of 286) with fewer unnecessary deferrals (13 of 178). On these
  runs the second checker adds cost, not detections.
- Missing or malformed evidence always defers (7 kinds, 178 of 178 each). A stale but well-formed plan is mostly **not**
  caught (99 of 178 admitted).
- Unknown word: repaired in 9 of 9 saved runs on new layouts once a person supplies the word "plate"; the gate finds the
  unknown word with a word list, not from the model's internals.

## Claims these results do not support

- That the probe knows more than the task's usual place. On normal runs the usual place misses by 1.5 to 2.0 cm and the
  probe by 2.7 to 5.7 cm.
- That the flag rule is validated. The corrected instructed point was chosen **after** job 13's results were seen.
  `metrics.json` also gives the rule chosen on half the runs and scored on the other half.
- That an unknown word can be detected from the model's internal state (0 of 53 flagged; distance AUC 0.54).
- That the repair is a practical fix. A person supplies the right word, and retyping the instruction would do the same.
- That the two destination checkers are statistically independent. They read different evidence of the same forward pass.
- That the gate predicts task failure: 11 of the 22 normal runs that failed their own task are admitted.
- Anything about another model, another benchmark or a real robot. Everything is replayed from the saved runs of one model.

## Where things are

| path | what it holds |
|---|---|
| `src/monitor/core.py` | loading the cache, the usual offsets, the typed-plan ridge, the circles |
| `src/monitor/gate.py` | claims, obligations, checkers, the gate and the policy |
| `src/monitor/injections.py` | the 9 kinds of injected fault |
| `src/monitor/receipt.py`, `pipeline.py` | receipts, trace, compute record |
| `src/run.py`, `src/evaluate.py`, `src/replay.py` | the commands |
| `utilities/verification/` | the course's receipt schema and validator, copied unchanged from the A1 starter kit |
| `config/smoke.yaml`, `config/cpu.yaml` | the smoke run and the CPU evaluation |
| `tests/` | 39 tests: the Section 3 recount, cache, checkers, gate invariant, policy, receipts, replay, the saved numbers computed again |
| `data/cache/` | the two caches and their manifests (SHA-256 of each cache and of every source file) |
| `scripts/build_cache.py` | how the cache was made from `evidence/experiment_H/job13/` (needs the evidence folder, not needed to grade) |
| `scripts/findings_check.py`, `scripts/build_findings_cache.py` | Section 3 recount, and how its cache was made |
| `scripts/lookup_check.py` | the post hoc lookup gate of Table 3 |
| `requirements.lock`, `environment/` | the lockfile and the records of the GPU environment |

The cache was built from the saved files of Amarel SLURM job 65069176 (one L40S, 15 h, 1,250 simulator runs). The GPU
was used only to make those runs; nothing graded needs it. Of the `evidence/` folder only small saved result files are in this repository:
`evidence/experiment_H/checks_after_job13/{lookup,probe_v2,word_flag}/`, `evidence/experiment_H/job13/summary/summary.md`,
`evidence/experiment_E/main/summary/summary.md` and `evidence/experiment_AB/main/summary/a_offline_cells.csv`.

## Demo video (to watch, not part of the reproduction)

`media/VLA_robot_demo_2026-12-14.mp4` (84 s, silent, captions) shows saved simulator runs from GPU job 13: a normal run,
a run that goes to the wrong object, and the unknown-word case of Section 3.4 ("put the bowl on the disc") with no edit
and with the activation and KV edits that take the bowl to the plate. It is footage of the GPU runs, cut together with
`media/make_robot_demo.py` (Pillow and ffmpeg); the source clips are part of the author's evidence folder and are not in
this repository. Nothing in the reproduction needs the video.

## How the code was written

The code was written with Claude Code (Anthropic) under my design and review; see `CONTRIBUTIONS.md`.
