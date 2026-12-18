# Lookup check (post hoc: tried on Dec 18, after every result of job 13 and its checks was seen)

Is the named object where its own task usually has it? Instruction and object position only.

Radius (cm): libero_10 3.02, libero_goal 1.77, libero_object 0.69, libero_spatial 2.02

Changed runs (320, all in libero_object):

| named object | robot went wrong | robot went right |
|---|---|---|
| not in its usual place | 278 | 9 |
| in its usual place | 8 | 25 |

| gate | wrong runs let through | normal runs stopped | right runs stopped |
|---|---|---|---|
| lookup only | 8 of 286 | 15 of 178 | 9 of 34 |
| probe flag only | 0 of 286 | 13 of 178 | 33 of 34 |
| typed-plan flag only | 6 of 286 | 27 of 178 | 14 of 34 |
| probe and typed plan (the gate) | 0 of 286 | 33 of 178 | 34 of 34 |
| lookup and typed plan (no activations) | 0 of 286 | 37 of 178 | 19 of 34 |
