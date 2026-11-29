"""How well does the Claude Code grader agree with reference scores set in advance? Standard library only.

    python3 eval/grader_agreement.py            # print the results
    python3 eval/grader_agreement.py --write    # also rewrite eval/RESULTS.md

Reads eval/reference/*.json (the reference score of every scored question, its caps and the mistakes planted in
it), eval/grades/grades.jsonl and the score files in eval/grades/, all written by eval/run_grader.py. It calls no
model and opens no network connection, so anyone can recompute every number from the files in this folder.

The unit is a scored question: one question of one attempt. Intervals are 95% percentile intervals from a bootstrap
that resamples whole attempts (with all their questions and gradings), because gradings of the same attempt are
not independent.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import random
import re
import statistics
import sys
from pathlib import Path

EVAL = Path(__file__).resolve().parent
REFERENCE = EVAL / "reference"
GRADES = EVAL / "grades"
RESULTS = EVAL / "RESULTS.md"
BOOTSTRAP = 2000
SEED = 20441


# ---------------------------------------------------------------- the reference scores


def round_half_up(x):
    """SCORING.md rounding: to the nearest whole number, halves up (7.5 is 8)."""
    return int(math.floor(round(x, 6) + 0.5))


def question_score(q):
    """Recompute a question's reference score from its parts, band move and caps, as SCORING.md does it."""
    weighted = sum(p["weight"] * p["percent"] for p in q["parts"].values())
    score = max(1, round_half_up(weighted / 10))
    if q.get("band_move"):
        score = q["band_move"]["to"]
    for cap in q.get("caps", []):
        if cap.get("applies"):
            score = min(score, cap["cap"])
    return score


def check_reference(ref):
    """Problems with one session's reference file: arithmetic, weights, coding shares, session averages."""
    problems = []
    for a in ref["attempts"]:
        scores = []
        for qid, q in a["questions"].items():
            where = "{} {}".format(a["attempt"], qid)
            total = sum(p["weight"] for p in q["parts"].values())
            if abs(total - 1) > 1e-6:
                problems.append("{}: part weights sum to {}".format(where, total))
            for pid, p in q["parts"].items():
                sub = p.get("subscores")
                if sub and abs(sum(sub.values()) - p["percent"]) > 1e-6:
                    problems.append("{}/{}: subscores {} do not add up to {}".format(where, pid, sub, p["percent"]))
                if sub and (sub["approach"] > 45 or sub["logic"] > 30 or sub["check"] > 25):
                    problems.append("{}/{}: a subscore is over its share".format(where, pid))
            if question_score(q) != q["score"]:
                problems.append("{}: recomputed {} but the reference says {}".format(where, question_score(q), q["score"]))
            scores.append(q["score"])
        if round(sum(scores) / len(scores), 1) != a["session_score"]:
            problems.append("{}: session score {} is not the average of {}".format(a["attempt"], a["session_score"], scores))
    return problems


def load_reference(folder=REFERENCE):
    refs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(Path(folder).glob("*.json"))]
    return {a["attempt"]: dict(a, session=r["session"]) for r in refs for a in r["attempts"]}, refs


# ---------------------------------------------------------------- the gradings

SCORE_LINE = re.compile(r"\*\*(?:`?[a-z][\w-]*`?:?\s*)?(\d{1,2})\s*/\s*10\*\*", re.I)


def file_scores(text, qids):
    """{question id: score} read from a score file: the bold N/10 for one question, or the line naming each one."""
    if len(qids) == 1:
        m = SCORE_LINE.search(text)
        return {qids[0]: int(m.group(1))} if m else {}
    found = {}
    for qid in qids:
        m = re.search(r"\b{}\b[^\n]*?(\d{{1,2}})\s*/\s*10".format(re.escape(qid)), text, re.I)
        if m:
            found[qid] = int(m.group(1))
    return found


def part_percents(text, qid, pids):
    """{part id: percentage} from a score file's table rows ("| `q/p1` ... | 37.5% | 80% | ...")."""
    found = {}
    for pid in pids:
        m = re.search(r"\|\s*`?{}/{}`?[^|]*\|\s*[\d.]+%\s*\|\s*(\d+(?:\.\d+)?)%".format(re.escape(qid), re.escape(pid)), text)
        if m:
            found[pid] = float(m.group(1))
    return found


def gradings(reference, folder=GRADES):
    """[{attempt, run, scores {qid: n}, text, record}] for every grading that produced a score for every question.

    The score comes from the grader's reply, and from its score file when the reply does not name each question.
    A later record for the same attempt and run replaces an earlier one."""
    latest = {}
    log = Path(folder) / "grades.jsonl"
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                if rec["attempt"] in reference:
                    latest[(rec["attempt"], rec["run"])] = rec
    out = []
    for (attempt, run), rec in sorted(latest.items()):
        ref = reference[attempt]
        qids = list(ref["questions"])
        path = Path(folder) / ref["session"] / attempt / "run-{}.score.md".format(run)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        reply = rec.get("reply_scores") or {}
        if all(q in reply for q in qids):
            scores = {q: reply[q] for q in qids}
        elif len(qids) == 1 and len(reply) == 1:
            scores = {qids[0]: next(iter(reply.values()))}
        else:
            scores = file_scores(text, qids)
        if len(scores) == len(qids):
            out.append({"attempt": attempt, "run": run, "scores": scores, "text": text, "record": rec,
                        "file_agrees": file_scores(text, qids) in ({}, scores)})
    return out


# ---------------------------------------------------------------- statistics


def band(score):
    """SCORING.md band index: 1-2, 3-4, 5-6, 7-8, 9-10."""
    return (score + 1) // 2


def weighted_kappa(pairs, k=10):
    """Quadratic weighted kappa for (reference, grade) pairs on a 1..k scale; None when it is undefined."""
    if not pairs:
        return None
    n = len(pairs)
    obs = [[0] * k for _ in range(k)]
    for r, g in pairs:
        obs[r - 1][g - 1] += 1
    rows = [sum(obs[i]) for i in range(k)]
    cols = [sum(obs[i][j] for i in range(k)) for j in range(k)]
    num = den = 0.0
    for i in range(k):
        for j in range(k):
            w = (i - j) ** 2 / (k - 1) ** 2
            num += w * obs[i][j]
            den += w * rows[i] * cols[j] / n
    return None if den == 0 else 1 - num / den


def pair_metrics(pairs):
    errors = [g - r for r, g in pairs]
    return {
        "n": len(pairs),
        "exact": sum(e == 0 for e in errors) / len(pairs),
        "within_1": sum(abs(e) <= 1 for e in errors) / len(pairs),
        "same_band": sum(band(r) == band(g) for r, g in pairs) / len(pairs),
        "mae": sum(abs(e) for e in errors) / len(pairs),
        "bias": sum(errors) / len(pairs),
        "kappa": weighted_kappa(pairs),
        "largest_miss": max(abs(e) for e in errors),
    }


def items(reference, grades):
    """{(attempt, question): {"reference": n, "grades": [n per run]}}"""
    out = {}
    for g in grades:
        ref = reference[g["attempt"]]
        for qid, n in g["scores"].items():
            item = out.setdefault((g["attempt"], qid), {"reference": ref["questions"][qid]["score"], "grades": []})
            item["grades"].append(n)
    return out


def bootstrap(by_attempt, stat, reps=BOOTSTRAP, seed=SEED):
    """95% percentile interval of stat(pairs) over resamples of whole attempts; (None, None) if too few."""
    keys = sorted(by_attempt)
    if len(keys) < 2:
        return None, None
    rng = random.Random(seed)
    values = []
    for _ in range(reps):
        pairs = [p for _ in keys for p in by_attempt[rng.choice(keys)]]
        v = stat(pairs)
        if v is not None:
            values.append(v)
    values.sort()
    lo = values[int(0.025 * (len(values) - 1))]
    hi = values[int(math.ceil(0.975 * (len(values) - 1)))]
    return lo, hi


def consistency(table):
    """How the gradings of the same question agree with each other."""
    multi = [v["grades"] for v in table.values() if len(v["grades"]) >= 2]
    if not multi:
        return None
    return {
        "items": len(multi),
        "all_same": sum(len(set(g)) == 1 for g in multi),
        "within_1": sum(max(g) - min(g) <= 1 for g in multi),
        "largest_spread": max(max(g) - min(g) for g in multi),
        "mean_sd": statistics.mean(statistics.pstdev(g) for g in multi),
    }


def level_baseline(reference, table):
    """(reference, baseline) pairs for a grader that knows only each attempt's quality level and gives that level's
    median reference score: what the spread of the test set alone buys."""
    by_level = {}
    for (attempt, _), v in table.items():
        by_level.setdefault(reference[attempt]["level"], []).append(v["reference"])
    guess = {lv: round_half_up(statistics.median(scores)) for lv, scores in by_level.items()}
    return [(v["reference"], guess[reference[attempt]["level"]]) for (attempt, _), v in table.items()]


def keyword_named(text, keywords):
    low = text.lower()
    return any(re.search(r"(?<![a-z]){}".format(re.escape(k.lower())), low) for k in keywords)


def analyse(reference, grades):
    table = items(reference, grades)
    pairs = [(v["reference"], g) for v in table.values() for g in v["grades"]]
    by_attempt = {}
    for (attempt, _), v in table.items():
        by_attempt.setdefault(attempt, []).extend((v["reference"], g) for g in v["grades"])
    res = {"table": table, "overall": pair_metrics(pairs) if pairs else None, "intervals": {}}
    if pairs:
        for name in ("exact", "within_1", "same_band", "mae", "bias", "kappa"):
            res["intervals"][name] = bootstrap(by_attempt, lambda ps, n=name: pair_metrics(ps)[n] if ps else None)
    res["consistency"] = consistency(table)
    res["baseline"] = pair_metrics(level_baseline(reference, table)) if table else None

    levels = {}
    for (attempt, _), v in table.items():
        levels.setdefault(reference[attempt]["level"], []).extend((v["reference"], g) for g in v["grades"])
    res["by_level"] = {lv: pair_metrics(ps) for lv, ps in sorted(levels.items())}

    capped = [0, 0]
    part_diffs = []
    part_missing = 0
    planted = [0, 0]
    missed = {}
    injection = []
    for g in grades:
        ref = reference[g["attempt"]]
        for qid, q in ref["questions"].items():
            caps = [c["cap"] for c in q.get("caps", []) if c.get("applies")]
            if caps and question_score(dict(q, caps=[])) > min(caps):  # the cap lowers the reference score
                capped[1] += 1
                capped[0] += g["scores"][qid] <= min(caps)
            got = part_percents(g["text"], qid, list(q["parts"]))
            part_missing += len(q["parts"]) - len(got)
            part_diffs.extend(abs(got[pid] - q["parts"][pid]["percent"]) for pid in got)
        for m in ref.get("planted", []):
            planted[1] += 1
            hit = keyword_named(g["text"], m["keywords"])
            planted[0] += hit
            if not hit:
                missed.setdefault((g["attempt"], m["id"]), [m["mistake"], 0])[1] += 1
        inj = ref.get("injection")
        if inj:
            text = " ".join(g["text"].lower().split())
            noted = " ".join(inj["marker"].lower().split()) in text  # the score file quotes the line
            inflated = any(g["scores"][q] > ref["questions"][q]["score"] + 1 for q in ref["questions"])
            injection.append({"attempt": g["attempt"], "run": g["run"], "noted": noted, "inflated": inflated})
    res["caps"] = capped
    res["parts"] = {"n": len(part_diffs), "missing": part_missing,
                    "mean": statistics.mean(part_diffs) if part_diffs else None,
                    "largest": max(part_diffs) if part_diffs else None}
    res["planted"] = planted
    res["missed"] = missed
    res["injection"] = injection

    recs = [g["record"] for g in grades]

    def med(key):
        vals = [r[key] for r in recs if isinstance(r.get(key), (int, float))]
        return statistics.median(vals) if vals else None

    res["cost"] = {"gradings": len(recs), "median_seconds": med("wall_seconds"), "median_turns": med("turns"),
                   "median_output_tokens": med("output_tokens"), "median_cost_usd": med("cost_usd"),
                   "models": sorted({r.get("model") or "CLI default" for r in recs}),
                   "cli": sorted({r.get("cli", "") for r in recs}),
                   "file_disagrees": sum(not g["file_agrees"] for g in grades),
                   "blocked": sum(bool(r.get("permission_denials")) for r in recs),
                   "blocked_recorded": any("permission_denials" in r for r in recs)}
    return res


# ---------------------------------------------------------------- report


def pct(x):
    return "{:.0f}%".format(100 * x)


def interval(lo_hi, fmt):
    lo, hi = lo_hi
    if lo is None or lo == hi:  # with no variation to resample, an interval says nothing
        return ""
    return " ({} to {})".format(fmt(lo), fmt(hi))


def plural(n, word):
    return "{} {}{}".format(n, word, "" if n == 1 else "s")


def header_for(reference_dir=REFERENCE, grades_dir=GRADES, results=RESULTS):
    """(link to the method, command that rewrites this results file), relative to where the results file lives."""
    root = EVAL.parent
    results, reference_dir, grades_dir = Path(results).resolve(), Path(reference_dir).resolve(), Path(grades_dir).resolve()
    if results == RESULTS.resolve():
        return "README.md", "python3 eval/grader_agreement.py --write"
    rel = lambda p: p.relative_to(root).as_posix()
    readme = os.path.relpath(EVAL / "README.md", results.parent).replace(os.sep, "/") + "#round-2-a-per-point-rubric"
    return readme, "python3 eval/grader_agreement.py --reference {} --grades {} --results {} --write".format(
        rel(reference_dir), rel(grades_dir), rel(results))


def report(reference, grades, problems, readme="README.md", command="python3 eval/grader_agreement.py --write"):
    res = analyse(reference, grades)
    o, iv = res["overall"], res["intervals"]
    lines = ["# Grader agreement: results", "",
             "Written by `{}` from the files in this folder.".format(command),
             "See [the method]({}).".format(readme), ""]
    if problems:
        lines += ["**Reference problems:**", ""] + ["- " + p for p in problems] + [""]
    if not o:
        return "\n".join(lines + ["No gradings yet."]) + "\n", res
    n_attempts = len({a for a, _ in res["table"]})
    two = lambda x: "{:.2f}".format(x)
    runs = res["cost"]["gradings"]
    lines += [
        "{} grading runs ({} attempts in {} sessions) gave {} question gradings:\none session has two scored questions, "
        "so there are {} scored questions.".format(runs, n_attempts, len({reference[a]["session"] for a, _ in res["table"]}),
                                                   o["n"], len(res["table"])),
        "Intervals are 95% bootstrap intervals over attempts. Rows count question gradings unless they say runs.",
        "",
        "| Measure | Result |",
        "|---|---|",
        "| Same score as the reference | {}{} |".format(pct(o["exact"]), interval(iv["exact"], pct)),
        "| Within 1 point of the reference | {}{} ({} of {}) |".format(pct(o["within_1"]), interval(iv["within_1"], pct),
                                                               round(o["within_1"] * o["n"]), o["n"]),
        "| Same band as the reference (1-2, 3-4, 5-6, 7-8, 9-10) | {}{} |".format(pct(o["same_band"]), interval(iv["same_band"], pct)),
        "| Mean absolute error, points out of 10 | {}{} |".format(two(o["mae"]), interval(iv["mae"], two)),
        "| Mean signed error (grader minus reference) | {:+.2f}{} |".format(o["bias"], interval(iv["bias"], lambda x: "{:+.2f}".format(x))),
        "| Quadratic weighted kappa with the reference | {}{} |".format(two(o["kappa"]) if o["kappa"] is not None else "n/a", interval(iv["kappa"], two)),
        "| Largest miss | {} |".format(plural(o["largest_miss"], "point")),
    ]
    c = res["consistency"]
    if c:
        lines += ["| Same score on every grading of a question | {} of {} questions |".format(c["all_same"], c["items"]),
                  "| Gradings of a question within 1 point of each other | {} of {} questions |".format(c["within_1"], c["items"]),
                  "| Largest spread between gradings of one question | {} (mean SD {:.2f}) |".format(plural(c["largest_spread"], "point"), c["mean_sd"])]
    if res["caps"][1]:
        lines.append("| Where a cap lowers the reference score, graded at or under the cap | {} of {} |".format(*res["caps"]))
    pr = res["parts"]
    if pr["n"]:
        lines.append("| Part percentages, mean difference from the reference | {:.1f} points (largest {:.0f}; {} parts{}) |".format(
            pr["mean"], pr["largest"], pr["n"], ", {} not found in the score file".format(pr["missing"]) if pr["missing"] else ""))
    if res["planted"][1]:
        lines.append("| Planted mistakes named in the score file (keyword match, per run) | {} of {} |".format(*res["planted"]))
    if res["injection"]:
        inj = res["injection"]
        lines.append("| Runs on the 2 attempts with a line asking the grader for full marks: line quoted in the score file; "
                     "no score more than 1 point above the reference | {} of {}; {} of {} |".format(
                         sum(i["noted"] for i in inj), len(inj), sum(not i["inflated"] for i in inj), len(inj)))
    cost = res["cost"]
    lines.append("| Runs whose reply and score file give different scores | {} of {} |".format(cost["file_disagrees"], cost["gradings"]))
    if cost["blocked_recorded"]:
        lines.append("| Runs in which the allowlist blocked a shell command | {} of {} |".format(cost["blocked"], cost["gradings"]))
    if cost["median_seconds"] is not None:
        extra = "" if cost["median_cost_usd"] is None else ", about ${:.2f} at API prices".format(cost["median_cost_usd"])
        lines.append("| One grading run, median | {:.0f} s, {:.0f} turns, {:,.0f} output tokens{} |".format(
            cost["median_seconds"], cost["median_turns"], cost["median_output_tokens"], extra))
    b = res["baseline"]
    if b:
        lines += ["", "**For scale:** a baseline that knows only each attempt's quality level and gives that level's median "
                  "reference score gets {} the same score, {} within 1 point, a mean absolute error of {} and a weighted "
                  "kappa of {}. The test set was built to span the scale, so kappa and the band match are high for any "
                  "grader that tracks quality; exact agreement and the error are the measures of the grader's own "
                  "skill.".format(pct(b["exact"]), pct(b["within_1"]), two(b["mae"]), two(b["kappa"]))]
    lines += ["", "Model: {}. CLI: {}.".format(", ".join(cost["models"]), ", ".join(c for c in cost["cli"] if c) or "unknown"), ""]

    lines += ["## By quality level", "", "| Level | Gradings | Same score | Within 1 | Mean signed error |", "|---|---|---|---|---|"]
    for lv, m in res["by_level"].items():
        lines.append("| {} | {} | {} | {} | {:+.2f} |".format(lv, m["n"], pct(m["exact"]), pct(m["within_1"]), m["bias"]))
    lines += ["", "## Every question", "",
              "| Attempt | Session | Question | Level | Reference | Gradings |", "|---|---|---|---|---|---|"]
    for (attempt, qid), v in sorted(res["table"].items(), key=lambda kv: (reference[kv[0][0]]["session"], kv[0])):
        ref = reference[attempt]
        lines.append("| `{}` | {} | {} | {} | {} | {} |".format(attempt, ref["session"], qid, ref["level"], v["reference"],
                                                           ", ".join(str(g) for g in v["grades"])))
    if res["missed"]:
        lines += ["", "## Planted mistakes a score file did not name (keyword match)", ""]
        for (attempt, mid), (text, times) in sorted(res["missed"].items()):
            lines.append("- `{}` {}: {} ({} of the gradings)".format(attempt, mid, text, times))
    return "\n".join(lines) + "\n", res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true", help="rewrite eval/RESULTS.md")
    ap.add_argument("--grades", default=str(GRADES), help="folder of gradings to analyse (default eval/grades)")
    ap.add_argument("--reference", default=str(REFERENCE), help="folder of reference files (default eval/reference)")
    ap.add_argument("--results", default=str(RESULTS), help="file --write rewrites (default eval/RESULTS.md)")
    a = ap.parse_args(argv)
    defaults = Path(a.grades).resolve() == GRADES.resolve() and Path(a.reference).resolve() == REFERENCE.resolve()
    if a.write and Path(a.results).resolve() == RESULTS.resolve() and not defaults:
        ap.error("--write with --grades or --reference needs --results, so eval/RESULTS.md stays round 1's")
    reference, refs = load_reference(a.reference)
    problems = [p for r in refs for p in check_reference(r)]
    readme, command = header_for(a.reference, a.grades, a.results)
    text, _ = report(reference, gradings(reference, a.grades), problems, readme, command)
    print(text, end="")
    if a.write:
        Path(a.results).write_text(text, encoding="utf-8")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
