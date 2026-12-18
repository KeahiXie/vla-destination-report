# Environments

| file | what it is | needed to grade |
|---|---|---|
| `../requirements.lock` | The lockfile of the CPU package: every package pinned with its SHA-256 hashes, made with `uv pip compile requirements.in --generate-hashes --universal`. numpy, PyYAML and pytest are at the versions the experiments ran with (the two files below). | **yes** |
| `../requirements.in` | The three direct dependencies the lockfile is compiled from. | no |
| `gpu_runs_amarel_pip_freeze.txt` | `pip freeze` of the environment on Amarel in which the GPU jobs ran (copy of `evidence/amarel_benchmark/environment/pip_freeze.txt`). | no |
| `gpu_runs_mac_pip_freeze.txt` | `pip freeze` of the Mac environment (copy of `evidence/environment/pip_freeze.txt`). | no |
| `../environment.yml` | The conda file that builds the GPU environment (lerobot, torch, LIBERO). Only for making new simulator runs. | no |

The graded commands need only `requirements.lock`. They load no model and never import torch (a test checks this).
