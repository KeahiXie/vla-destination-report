"""Recount every number of Section 3 of the report (the finding) from the saved GPU runs.

CPU only, no network, about a second. Reads data/cache/findings_runs.jsonl.gz (one line per simulator run,
packed by scripts/build_findings_cache.py from the record.json files of GPU jobs 2 to 8, 11 and 13), checks the
file against its SHA-256 in data/cache/FINDINGS_MANIFEST.json, recounts each number and compares it with the
number printed in the report. Writes experiments/findings.md and experiments/findings.json.
Exit status 0 if every number matches, 1 if any differs.

A run "works" when the bowl lands on the target of the swapped-in (donor) instruction, as the simulator's own
"on" check decides (field landed_on_swapped_in_target of the run record). The 55 starting states are the 20 of
jobs 2 to 8 (s10 to s19 of each instruction) and the 35 of job 11 (s22 to s39).

Usage: python -m scripts.findings_check [--config config/cpu.yaml]
"""
import argparse
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "data/cache/findings_runs.jsonl.gz"
MANIFEST = ROOT / "data/cache/FINDINGS_MANIFEST.json"
OUT = ROOT / "experiments"
AFTER = "after_noun"


def load():
    raw = CACHE.read_bytes()
    want = json.loads(MANIFEST.read_text())["sha256"]
    got = hashlib.sha256(raw).hexdigest()
    if got != want:
        sys.exit(f"stop: {CACHE.name} sha256 {got} does not match the manifest {want}")
    return [json.loads(line) for line in gzip.decompress(raw).splitlines()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/cpu.yaml", help="accepted for symmetry with the other commands; not read")
    ap.parse_args()
    runs = load()
    ab = [r for r in runs if r["source"] in ("AB", "AB_step3")]
    partb = [r for r in runs if r["source"] == "H_partB"]
    states = sorted({r["state"] for r in ab if r["kind"] == "act_swap" and r.get("phase") is None})

    def count(pick, field="landed_on_swapped_in_target", rows=ab):
        sel = [r for r in rows if pick(r)]
        return sum(bool(r[field]) for r in sel), len(sel)

    def one_layer(kind, group, layer, source=None):
        return count(lambda r: r["kind"] == kind and r["group"] == group and r.get("phase") is None
                     and r["layers"] == [layer] and (source is None or r["source"] == source))

    def kv(layers):
        return count(lambda r: r["kind"] == "kv_swap" and r["group"] == AFTER and r["layers"] == list(layers))

    def part(group, layer, which):
        return count(lambda r: r["kind"] == "act_swap" and r["group"] == group and r.get("part") == which
                     and r["layers"] == [layer] and str(r.get("phase", "")).startswith("act_parts"))

    def frac(c):
        return f"{c[0]} of {c[1]}"

    rows = []  # (section, claim, report, computed, matches)

    def add(section, claim, report, computed, ok):
        rows.append({"section": section, "claim": claim, "report": report, "computed": computed, "matches": bool(ok)})

    def exact(section, claim, report_k, report_n, c):
        add(section, claim, f"{report_k} of {report_n}", frac(c), c == (report_k, report_n))

    # Setup: reference runs
    exact("2", "no edit: bowl on its instructed target", 55, 55,
          count(lambda r: r["kind"] == "no_edit" and r["state"] in states, "landed_on_own_target"))
    exact("2", "other instruction, no edit: bowl on the other target", 45, 55,
          count(lambda r: r["kind"] == "opposite" and r.get("phase") is None))
    add("2", "starting states", "55", str(len(states)), len(states) == 55)

    # 3.1 activation swap, one layer
    noun = [one_layer("act_swap", "noun", L)[0] for L in range(32)]
    after = [one_layer("act_swap", AFTER, L)[0] for L in range(32)]
    last = [one_layer("act_swap", "last", L)[0] for L in range(32)]
    ns = {one_layer("act_swap", g, L)[1] for g in ("noun", AFTER, "last") for L in range(32)}
    add("3.1", "every one-layer activation swap point has 55 runs", "55", ",".join(map(str, sorted(ns))), ns == {55})
    add("3.1", "noun, layers 0 to 13", "35 to 48 of 55", f"{min(noun[:14])} to {max(noun[:14])} of 55",
        (min(noun[:14]), max(noun[:14])) == (35, 48))
    add("3.1", "noun, layers 15 to 31", "0", str(max(noun[15:])), max(noun[15:]) == 0)
    best = max(range(32), key=lambda L: after[L])
    add("3.1", "tokens after the noun: best layer", "16 (38 of 55)", f"{best} ({after[best]} of 55)", (best, after[best]) == (16, 38))
    add("3.1", "tokens after the noun, layers 0 to 13 and 21 to 31", "0",
        str(max(after[:14] + after[21:])), max(after[:14] + after[21:]) == 0)
    add("3.1", "tokens after the noun, layers 15 to 19", "works (best 16)", ", ".join(f"L{L} {after[L]}" for L in range(15, 20)), True)
    add("3.1", "last token, every layer", "0 of 55", str(max(last)), max(last) == 0)
    exact("3.1", "layer 14, noun alone", 4, 55, one_layer("act_swap", "noun", 14))
    exact("3.1", "layer 14, tokens after the noun alone", 3, 55, one_layer("act_swap", AFTER, 14))
    exact("3.1", "layer 14, noun and tokens after it together", 43, 55,
          count(lambda r: r.get("phase") == "act_noun_and_after" and r["layers"] == [14]))
    rnd = [count(lambda r, L=L: r["kind"] == "random" and r["layers"] == [L]) for L in (8, 16, 24)]
    add("3.1", "random edit of the same size (layers 8, 16, 24)", "0 of 55",
        ", ".join(frac(c) for c in rnd), all(c == (0, 55) for c in rnd))
    exact("3.1", "new starting states: tokens after the noun, layer 17", 15, 35, one_layer("act_swap", AFTER, 17, "AB_step3"))
    groups = [r for r in ab if r.get("phase") in ("act_groups_neighbours", "act_groups_random") and r["group"] == AFTER]
    by = {}
    for r in groups:
        k = tuple(r["layers"])
        by.setdefault(k, [0, 0])
        by[k][0] += bool(r["landed_on_swapped_in_target"])
        by[k][1] += 1
    with_14_19 = [v[0] for k, v in by.items() if any(14 <= L <= 19 for L in k)]
    add("3.1", "groups of layers at the tokens after the noun that hold a layer 14 to 19 (first 20 states)",
        "11 to 17 of 20", f"{min(with_14_19)} to {max(with_14_19)} of 20", (min(with_14_19), max(with_14_19)) == (11, 17))
    exact("3.1", "group layers 20 to 23, activation swap (first 20 states)", 2, 20, tuple(by[tuple(range(20, 24))]))
    exact("3.1", "group layers 24 to 31, activation swap (first 20 states)", 0, 20, tuple(by[tuple(range(24, 32))]))

    # 3.2 KV swap at the tokens after the noun
    kv1 = [one_layer("kv_swap", AFTER, L) for L in range(32)]
    add("3.2", "KV swap, one layer, every layer", "0 of 55", f"max {max(c[0] for c in kv1)} (runs per layer {min(c[1] for c in kv1)} to {max(c[1] for c in kv1)})",
        max(c[0] for c in kv1) == 0)
    for L, k in ((20, 26), (21, 10)):
        exact("3.2", f"KV layers {L} to 31", k, 55, kv(range(L, 32)))
    z = [kv(range(L, 32))[0] for L in range(22, 31)]
    add("3.2", "KV layers L to 31, L = 22 to 30", "0", str(max(z)), max(z) == 0)
    z = [kv(range(0, L + 1))[0] for L in range(1, 21)]
    add("3.2", "KV layers 0 to L, L = 1 to 20", "0", str(max(z)), max(z) == 0)
    for L, k in ((21, 11), (22, 24), (23, 40)):
        exact("3.2", f"KV layers 0 to {L}", k, 55, kv(range(0, L + 1)))
    exact("3.2", "KV layers 20 to 23 alone", 25, 55, kv(range(20, 24)))
    exact("3.2", "KV layers 20 to 21", 1, 55, kv((20, 21)))
    exact("3.2", "KV layers 22 to 23", 0, 55, kv((22, 23)))
    exact("3.2", "KV layers 16 to 23", 38, 55, kv(range(16, 24)))
    exact("3.2", "KV layers 16 to 19", 0, 55, kv(range(16, 20)))
    for g in ("noun", "last"):
        exact("3.2", f"KV {g}, all 32 layers", 0, 55,
              count(lambda r, g=g: r.get("phase") == "kv_all_layers" and r["group"] == g))

    # 3.3 readable and hidden parts, six places
    places = [("noun", 4), ("noun", 8), ("noun", 12), (AFTER, 16), (AFTER, 17), (AFTER, 18)]
    for which in ("readable", "readable_scaled"):
        cs = [part(g, L, which) for g, L in places]
        add("3.3", f"{which.replace('_', ' ')} part at the six places", "0 of 55 at each",
            ", ".join(f"{g} L{L}: {frac(c)}" for (g, L), c in zip(places, cs)), all(c == (0, 55) for c in cs))
    exact("3.3", "hidden part, tokens after the noun, layer 16", 36, 55, part(AFTER, 16, "hidden"))

    # 3.4 unknown word "disc", job 13 Part B, layouts 31 to 39
    def b(kind, lo, hi):
        return count(lambda r: r["kind"] == kind and r.get("word") == "disc" and lo <= r["layout"] <= hi
                     and r["run"].startswith("b3"), "check_passed", partb)
    exact("3.4", "unknown word, no edit (layouts 31 to 39)", 1, 9, b("no_edit", 31, 39))
    exact("3.4", "activation swap, layer 16 (layouts 31 to 39)", 9, 9, b("act_swap", 31, 39))
    exact("3.4", "KV swap, layers 16 to 23 (layouts 31 to 39)", 9, 9, b("kv_swap", 31, 39))
    exact("3.4", "random edit (layouts 31 to 39)", 2, 9, b("random", 31, 39))
    exact("4", "repair, activation swap (layouts 22 to 30)", 8, 9, b("act_swap", 22, 30))

    OUT.mkdir(exist_ok=True)
    ok = all(r["matches"] for r in rows)
    lines = ["# Section 3 of the report, recounted from the saved runs", "",
             f"Source: `{CACHE.relative_to(ROOT)}` ({len(runs)} runs, sha256 checked). "
             f"{sum(r['matches'] for r in rows)} of {len(rows)} numbers match the report.", "",
             "| section | claim | report | recounted | match |", "|---|---|---|---|---|"]
    lines += [f"| {r['section']} | {r['claim']} | {r['report']} | {r['computed']} | {'yes' if r['matches'] else '**NO**'} |" for r in rows]
    lines += ["", "One-layer activation swap, runs (of 55) on the swapped-in target, layers 0 to 31:", "",
              f"- noun: {noun}", f"- tokens after the noun: {after}", f"- last token: {last}", ""]
    (OUT / "findings.md").write_text("\n".join(lines))
    (OUT / "findings.json").write_text(json.dumps({"runs": len(runs), "all_match": ok, "checks": rows,
                                                   "one_layer_activation_swap": {"noun": noun, "after_noun": after, "last": last}}, indent=1) + "\n")
    print("\n".join(lines))
    print(f"wrote experiments/findings.md, experiments/findings.json. All match: {ok}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
