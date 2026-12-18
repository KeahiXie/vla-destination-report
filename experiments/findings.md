# Results from saved runs (Sections 2–3, Section 4.3, Table 2 and Appendix C)

Source: `data/cache/findings_runs.jsonl.gz` (23808 runs, sha256 checked). 46 of 46 numbers match the report.

| section | claim | report | recounted | match |
|---|---|---|---|---|
| 2 | no edit: bowl on its instructed target | 55 of 55 | 55 of 55 | yes |
| 2 | other instruction, no edit: bowl on the other target | 45 of 55 | 45 of 55 | yes |
| 2 | starting states | 55 | 55 | yes |
| 3.1 | every one-layer activation swap point has 55 runs | 55 | 55 | yes |
| 3.1 | noun, layers 0 to 13 | 35 to 48 of 55 | 35 to 48 of 55 | yes |
| 3.1 | noun, layers 15 to 31 | 0 | 0 | yes |
| 3.1 | tokens after the noun: best layer | 16 (38 of 55) | 16 (38 of 55) | yes |
| 3.1 | tokens after the noun, layers 0 to 13 and 21 to 31 | 0 | 0 | yes |
| 3.1 | tokens after the noun, layers 15 to 19 | works (best 16) | L15 30, L16 38, L17 30, L18 27, L19 23 | yes |
| 3.1 | last token, every layer | 0 of 55 | 0 | yes |
| 3.1 | layer 14, noun alone | 4 of 55 | 4 of 55 | yes |
| 3.1 | layer 14, tokens after the noun alone | 3 of 55 | 3 of 55 | yes |
| 3.1 | layer 14, noun and tokens after it together | 43 of 55 | 43 of 55 | yes |
| 3.1 | random edit of the same size (layers 8, 16, 24) | 0 of 55 | 0 of 55, 0 of 55, 0 of 55 | yes |
| 3.1 | new starting states: tokens after the noun, layer 17 | 15 of 35 | 15 of 35 | yes |
| Appendix C | groups of layers at the tokens after the noun that hold a layer 14 to 19 (first 20 states) | 11 to 17 of 20 | 11 to 17 of 20 | yes |
| Appendix C | group layers 20 to 23, activation swap (first 20 states) | 2 of 20 | 2 of 20 | yes |
| Appendix C | group layers 24 to 31, activation swap (first 20 states) | 0 of 20 | 0 of 20 | yes |
| 3.2 | KV swap, one layer, every layer | 0 of 55 | max 0 (runs per layer 20 to 55) | yes |
| Appendix C | KV layers 20 to 31 | 26 of 55 | 26 of 55 | yes |
| Appendix C | KV layers 21 to 31 | 10 of 55 | 10 of 55 | yes |
| Appendix C | KV layers L to 31, L = 22 to 30 | 0 | 0 | yes |
| Appendix C | KV layers 0 to L, L = 1 to 20 | 0 | 0 | yes |
| Appendix C | KV layers 0 to 21 | 11 of 55 | 11 of 55 | yes |
| Appendix C | KV layers 0 to 22 | 24 of 55 | 24 of 55 | yes |
| Appendix C | KV layers 0 to 23 | 40 of 55 | 40 of 55 | yes |
| 3.2 | KV layers 20 to 23 alone | 25 of 55 | 25 of 55 | yes |
| 3.2 | KV layers 20 to 21 | 1 of 55 | 1 of 55 | yes |
| 3.2 | KV layers 22 to 23 | 0 of 55 | 0 of 55 | yes |
| 3.2 | KV layers 16 to 23 | 38 of 55 | 38 of 55 | yes |
| 3.2 | KV layers 16 to 19 | 0 of 55 | 0 of 55 | yes |
| Appendix C | KV noun, all 32 layers | 0 of 55 | 0 of 55 | yes |
| Appendix C | KV last, all 32 layers | 0 of 55 | 0 of 55 | yes |
| 3.3 | readable part at the six places | 0 of 55 at each | noun L4: 0 of 55, noun L8: 0 of 55, noun L12: 0 of 55, after_noun L16: 0 of 55, after_noun L17: 0 of 55, after_noun L18: 0 of 55 | yes |
| 3.3 | readable scaled part at the six places | 0 of 55 at each | noun L4: 0 of 55, noun L8: 0 of 55, noun L12: 0 of 55, after_noun L16: 0 of 55, after_noun L17: 0 of 55, after_noun L18: 0 of 55 | yes |
| 3.3 | hidden part, tokens after the noun, layer 16 | 36 of 55 | 36 of 55 | yes |
| 3.4 | unknown word, no edit (layouts 31 to 39) | 1 of 9 | 1 of 9 | yes |
| 3.4 | activation swap, layer 16 (layouts 31 to 39) | 9 of 9 | 9 of 9 | yes |
| 3.4 | KV swap, layers 16 to 23 (layouts 31 to 39) | 9 of 9 | 9 of 9 | yes |
| 3.4 | random edit (layouts 31 to 39) | 2 of 9 | 2 of 9 | yes |
| 4 | repair, activation swap (layouts 22 to 30) | 8 of 9 | 8 of 9 | yes |
| 3.1 | one token after the noun at a time: best token (offline, 6 states, 1 planning step) | a quarter of the way (the comma before "Actions") | position 179, 0.25 of the way (layer 15, 6 states) | yes |
| 3.1 | every other single token | under 5% | at most 4.2% | yes |
| Table 2 | late change: probe at the steering place right about the robot (runs on the other target) | 0 of 59 | 0.0% of 59 | yes |
| Table 2 | late change: the probe that was best on swap runs (all action tokens, layer 23; job 13 Part A) | 49% of 59 | 49.2% of 59 | yes |
| 4.3 | normal runs of all 40 LIBERO tasks that complete their task | 722 of 800 | 722 of 800 | yes |

One-layer activation swap, runs (of 55) on the swapped-in target, layers 0 to 31:

- noun: [46, 44, 45, 48, 42, 44, 47, 46, 46, 42, 42, 38, 35, 36, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
- tokens after the noun: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 30, 38, 30, 27, 23, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
- last token: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
