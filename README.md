# Where Is the Robot Going?

**Steering a Robot's Destination and Predicting Its Next Grasp**

Keahi Xie · Rutgers ECE 432/532 · Fall 2026

A robot is holding a bowl. Change one word in its instruction from “plate” to “stove” and the same arm must carry the same bowl somewhere else. Where inside the model does that word begin to change the motion?

We tested this in VLA-0-Smol (0.5B) on LIBERO. By copying selected activations between two passes on the same images, we mapped where an edit could redirect the bowl. **That map guided a repair that increased successful placements from 1 of 9 to 9 of 9.**

[Read the full report](report/report.pdf) · [Watch the 84-second demo](media/VLA_robot_demo_2026-12-14.mp4) · [Reproduce the results](#cpu-reproduction) · [Inspect the steering results](experiments/findings.md) · [Review the monitor evaluation](experiments/summary.md)

## Where an edit changes the destination

We started with the bowl already lifted to isolate placement from grasping. Across 55 starting states, the most effective edit depended on both the layer and the token position.

| Layers | What happened |
|---|---|
| 0–13 | Swapping the destination noun redirected the bowl in 35–48 of 55 runs, depending on the layer. |
| 14 | Swapping the noun and the following tokens together worked in 43 runs. Swapping either group alone worked in only 4 or 3. |
| 15–19 | The effect shifted to the tokens after the noun. Layer 16 gave the most switches in this group. |
| 20–23 | Swapping the attention cache across this block redirected 25 of 55 runs. No individual cache layer did so alone. |

### Does the word signal steer the arm?

We split the layer 16 edit into a component along the model's output directions for “plate” and “stove” and a component perpendicular to them.

| Edit after the noun at layer 16 | Bowl reached the alternate target |
|---|---:|
| Full activation swap | 38/55 |
| Component in the two-word plane | 0/55 |
| Perpendicular component | 36/55 |
| Random edit of the same size | 0/55 |

Most of the steering effect survived when we removed the component aligned with those two words.

### Applying the map to an unfamiliar word

The instruction called the plate a “disc,” a word absent from the training instructions. A person supplied “plate” as the intended word. We ran the corrected instruction on the same images and copied the 43 positions after the noun at layer 16 into the original run.

| Intervention | Successful placements on nine held-back layouts |
|---|---:|
| No edit | 1/9 |
| Random edit | 2/9 |
| Layer 16 activation swap | 9/9 |
| Attention cache swap at layers 16–23 | 9/9 |

The location identified with two familiar destinations also worked on this new error. We could have used the corrected plan directly, so the experiment does not establish an advantage over rewording the instruction.

## From steering to monitoring

Could a probe warn us before a wrong action? We first changed the instruction late in a run. In all 59 cases where the arm continued toward the old target, the word probe at the steering location followed the new instruction.

For an earlier warning, we switched from predicting where a lifted bowl would land to predicting **which object the robot would grasp next**. We fitted a position probe on layouts 0–9 and selected its layer and token on layouts 10–14. The best locations were in layers 3–8. We evaluated normal runs on layouts 15–19.

### How the gate works

The gate uses the instruction, the named object's simulator position and two predictions of where the gripper will close. One prediction comes from a hidden state and the other from the 56 numbers in the action plan. Both come from the same model pass and may share failure modes.

| Evidence | Decision |
|---|---|
| All required checks ran and passed for a supported instruction | Act |
| Missing or malformed evidence, conflicting predictions, or unsupported sentence with known words | Defer |
| Both grasp predictions fail | Hand off |
| Unknown word with a human replacement, saved edited run and passing self-patch check | Repair |
| Unknown word without all three repair requirements | Hand off |

[Gate implementation](src/monitor/gate.py) · [Fault injection](src/monitor/injections.py) · [Example receipt](experiments/receipt.json)

### Why catching every error was misleading

We classified 171 of 200 instruction changes and 115 of 120 position exchanges as errors. In 280 of these 286 runs, the gripper first closed away from the named object. In the other six, it first closed at the named object but the simulator never recorded task success.

The original gate stopped **all 320 changed runs**, including all 34 correct responses. We then replaced the position probe with a lookup of the named object's usual position while keeping the plan check.

| Monitor | Incorrect changed runs admitted | Successful normal runs stopped | Successful changed runs stopped |
|---|---:|---:|---:|
| Always act | 286/286 | 0/178 | 0/34 |
| Probe only | 0/286 | 13/178 | 33/34 |
| Plan only | 6/286 | 27/178 | 14/34 |
| Lookup only (post hoc) | 8/286 | 15/178 | 9/34 |
| Probe + plan (original) | 0/286 | 33/178 | 34/34 |
| Lookup + plan (post hoc) | 0/286 | 37/178 | 19/34 |

The lookup alone missed eight errors. Paired with the plan check, it caught all 286 errors and let 15 more correct responses to changes proceed but stopped four more successful normal runs. Overall, false stops fell from 67 to 56 out of 212 successes. We chose the lookup and the centre of the acceptance region after seeing results. Both need testing on fresh layouts.

The policy completed 722 of 800 normal runs across 40 tasks. On the reporting layouts the gate admitted 11 of 22 normal runs that eventually failed. Checking the first grasp cannot guarantee success on the whole task.

### Failure injection

Every requested checker ran on the 583 original cases. We then injected 11 faults separately into each of 178 successful normal runs.

| Fault | Runs stopped |
|---|---:|
| Missing or malformed evidence, seven conditions | 178/178 per condition |
| Probe shifted by 2, 5 or 10 cm | 48, 111 or 154 of 178, respectively |
| Stale plan from a different task | 79/178 |

The gate admitted 99 stale plans. A well-formed plan can still belong to the wrong scene. All decisions were replayed from one model's simulator runs.

## CPU reproduction

Run from the repository root with Python 3.10 or 3.11. Only dependency installation needs network access. The commands read cached evidence without loading the model or running a simulator.

~~~bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --require-hashes -r requirements.lock

pytest -q
python -m src.run --config config/smoke.yaml --device cpu
python -m src.evaluate --config config/cpu.yaml --device cpu
python -m utilities.verification.validate --strict experiments/receipt.json
~~~

Verify the research findings, the post hoc lookup and the full decision trace.

~~~bash
python -m scripts.findings_check --config config/cpu.yaml
python -m scripts.lookup_check --config config/cpu.yaml
python -m utilities.verification.validate --strict experiments/receipt_fail_closed.json
python -m src.replay experiments/trace_cpu.jsonl
~~~

Expected results are 39 passing tests, 46 matching findings, two valid receipts and 2,541 identical replay decisions. The reported CPU evaluation took 1.68 seconds and 122.4 MB peak memory on four cores. Runtime and memory vary by machine.

### Report and evidence guide

| Report | Where to check |
|---|---|
| Sections 2–3 and Appendix C | [Steering checks](experiments/findings.md) and [data for Figures 1–3](experiments/figures/) from `scripts.findings_check` |
| Section 4.1 and Table 2 | [Late instruction changes](evidence/experiment_E/main/summary/summary.md) and [job 13 summary](evidence/experiment_H/job13/summary/summary.md). Rows 2, 4 and 5 use saved [probe](evidence/experiment_H/checks_after_job13/probe_v2/) and [word](evidence/experiment_H/checks_after_job13/word_flag/) results. The CPU commands do not recompute those rows. |
| Section 4.2 and Table 1 | [Claims, obligations and decisions](src/monitor/gate.py) and [course validator](utilities/verification/) |
| Sections 4.3–4.5, Table 3 and Figure 6 | [Evaluation summary](experiments/summary.md), [metrics](experiments/metrics.json) and [lookup comparison](evidence/experiment_H/checks_after_job13/lookup/) |
| Appendix B | [Smoke configuration](config/smoke.yaml), [CPU configuration](config/cpu.yaml), [compute record](experiments/compute.json) and [tests](tests/) |

The original probe monitor produces the receipts. The main receipt includes representative decisions and the run summary. The [fail-closed receipt](experiments/receipt_fail_closed.json) contains no action approvals. The complete [CPU trace](experiments/trace_cpu.jsonl) records every decision for deterministic replay.

### Cached evidence and compute

| Cache | Contents | Build script |
|---|---|---|
| `data/cache/findings_runs.jsonl.gz` | 23,808 simulator records from jobs 2–8, 11 and 13 Part B | [Build steering cache](scripts/build_findings_cache.py) |
| `data/cache/job13_cache.json.gz` | 1,250 runs, probe predictions and repair checks | [Build monitor cache](scripts/build_cache.py) |

The [cache manifests](data/cache/) store SHA-256 hashes for the caches and source files. Rebuilding the caches requires the original evidence folder (about 5 GB), which is kept separately. The provided caches are sufficient for the CPU checks above.

Rutgers Amarel job 13 (SLURM 65069176) used one NVIDIA L40S for 15 hours. This excludes earlier jobs. The demo uses recorded simulator footage and is optional for reproduction.

## Contributions

See [CONTRIBUTIONS.md](CONTRIBUTIONS.md) for the author's role, AI assistance and third-party resources.
