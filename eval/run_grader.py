"""Grade every study attempt with Claude Code, several times, each time in a fresh copy of the repository.

    python3 eval/run_grader.py --runs 3                 # every attempt, 3 gradings each
    python3 eval/run_grader.py --runs 1 --only 20440108-201500
    python3 eval/run_grader.py --list                   # the attempts and their sessions

Needs the Claude Code CLI (`claude`, or the path in $CLAUDE_BIN), signed in. This is the only part of the study that
calls a model; eval/grader_agreement.py computes every number from the files this writes, with no model and no network.

Each grading:
1. copies the app (no eval/, .git or userdata/) into a new temporary folder and builds the practice data there;
2. puts the one attempt and its runs log under userdata/attempts/<session>/, exactly where the app saves one;
3. sends the request the page tells a user to type, "Read rubric/GRADING.md, then score <session>", through
   `claude -p`, with a fixed allowlist (read and write files, python3, sqlite3 and a few shell commands: cd, pwd,
   ls, cat, head, tail, wc, grep, echo, printf, sort, find), no MCP servers, WebFetch and WebSearch off, and no
   saved session. Two changes for an unattended run: it writes the score file and skips the review, and a one-line
   system note says the current folder is the app's root, because a command that combines cd with another one
   (cd x && python3 ...) can't be approved without a person;
4. keeps the score file it wrote (machine paths removed, and its links to rubric/ and grader_notes/ adjusted for
   the --out folder) and the CLI's JSON summary (time, turns, tokens, cost, blocked commands), then deletes the folder.

The grader is given a copy without eval/: not the reference scores, not the planted mistakes, not other gradings.

The allowlist is not a sandbox. python3 can run any code and reach the network, and sqlite3 and find can start
other commands, all as you. What stops the grader from acting on text in an attempt is the rule in
rubric/GRADING.md, so grade this way only attempts you wrote or have read (see SECURITY.md). Two things limit the
damage if that rule fails: the CLI gets a short environment (grading_env), not everything set in your shell, and it
runs in its own process session, so a grading that passes the time limit is stopped with the processes it started.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVAL = ROOT / "eval"
ATTEMPTS = EVAL / "attempts"
GRADES = EVAL / "v2" / "grades"  # round 1 (eval/grades/) used the answer keys before their Points tables

REQUEST = (
    "Read rubric/GRADING.md, then score {session}\n\n"
    "This is an unattended grading run: write the score file only, not the review, and don't ask questions. "
    "When the score file is written, reply with only the score, one line per scored question, "
    "in the form `<question id>: N/10`."
)
ALLOWED_TOOLS = [
    "Read", "Glob", "Grep", "Write", "Edit",
    "Bash(python3:*)", "Bash(sqlite3:*)", "Bash(cd:*)", "Bash(pwd)", "Bash(ls:*)", "Bash(cat:*)", "Bash(head:*)",
    "Bash(tail:*)", "Bash(wc:*)", "Bash(grep:*)", "Bash(echo:*)", "Bash(printf:*)", "Bash(sort:*)", "Bash(find:*)",
]
DENIED_TOOLS = ["WebFetch", "WebSearch"]
# Unattended runs can't approve a command that combines cd with another one, so the grader is told it is already in
# the app folder.
SYSTEM_NOTE = ("The current folder is the app's root folder. Run shell commands from it with relative paths, one "
               "command per call, and don't start a command with cd.")
TOP_LEVEL_SKIP = {".git", ".github", "eval", "userdata", "data"}


def skip(folder, names):
    """What shutil.copytree leaves out: eval/, data/, .git and userdata/ at the top, caches anywhere."""
    top = Path(folder) == ROOT
    return {n for n in names if (top and n in TOP_LEVEL_SKIP) or n in ("__pycache__", ".DS_Store") or n.endswith(".pyc")}


SECONDS = 1800

REPLY_LINE = re.compile(r"`?\b([a-z][\w-]*)\s*:\s*\**(\d{1,2})\s*/\s*10\b")


def attempts():
    """[(session, attempt id, attempt path)] for every attempt under eval/attempts/, in a stable order."""
    out = []
    for path in sorted(ATTEMPTS.glob("*/*.json")):
        out.append((path.parent.name, path.stem, path))
    return out


def parse_reply(text):
    """{question id: score} from the grader's final reply, or {} when it holds no score lines."""
    found = {}
    for qid, n in REPLY_LINE.findall(text or ""):
        if 1 <= int(n) <= 10:
            found[qid] = int(n)
    return found


def scrub(text, *roots):
    """Machine paths out of saved text: the grading folder becomes '.', the home folder '~'."""
    for root in roots:
        text = text.replace(str(root), ".")
    return text.replace(str(Path.home()), "~")


# What the CLI keeps from this process's environment: enough to find programs, know the user and the terminal, keep
# the locale, and sign in (the CLI reads its settings and any API key from names that start ANTHROPIC_ or CLAUDE_).
# Nothing else, so cloud credentials and other tokens set in the shell never reach a command the grader runs. If the
# CLI needs a proxy or certificate variable on your network, add its name to ENV_KEPT.
ENV_KEPT = ("PATH", "HOME", "USER", "LOGNAME", "SHELL", "TMPDIR", "LANG", "TERM")
ENV_KEPT_PREFIXES = ("LC_", "ANTHROPIC_", "CLAUDE_")
ENV_DROPPED = ("ANTHROPIC_LOG",)


def grading_env(environ=None):
    """The short environment a grading runs with: the names in ENV_KEPT and those with an ENV_KEPT_PREFIXES prefix.
    An API key in ANTHROPIC_API_KEY is kept, because the CLI may need it, so the grader's commands can read it."""
    environ = os.environ if environ is None else environ
    return {name: value for name, value in environ.items()
            if (name in ENV_KEPT or name.startswith(ENV_KEPT_PREFIXES)) and name not in ENV_DROPPED}


class Stopped(RuntimeError):
    """The run is being stopped, so this grading was not started."""


_LIVE = set()  # the CLI processes still running, so that Ctrl+C can stop them: they are not in this process's group
_LIVE_LOCK = threading.Lock()
_STOPPING = False  # set by stop_live(): no grading starts after it


def kill_group(proc):
    """Stop the CLI and everything it started that stayed in its process group."""
    if os.name == "posix":
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass  # nothing is left in the group
    try:
        proc.kill()
    except OSError:
        pass


def stop_live():
    """Stop every grading still running and let no other start. Returns how many there were."""
    global _STOPPING
    with _LIVE_LOCK:
        _STOPPING = True
        live = list(_LIVE)
    for proc in live:
        kill_group(proc)
    return len(live)


def run_cli(cmd, cwd, env, seconds):
    """Run the CLI and return (exit code, stdout, stderr).

    It runs in its own process session (on POSIX), so when it passes `seconds` it is stopped together with the
    commands it started, which would otherwise run on in a folder that is about to be deleted; then
    subprocess.TimeoutExpired is raised. A process that moves itself to another session is not followed."""
    own_group = {"start_new_session": True} if os.name == "posix" else {}
    with _LIVE_LOCK:  # the check and the start together, so nothing starts once stop_live() has run
        if _STOPPING:
            raise Stopped("the run is being stopped")
        proc = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, **own_group)
        _LIVE.add(proc)
    try:
        out, err = proc.communicate(timeout=seconds)
    except BaseException:  # the time limit, or the run being stopped
        kill_group(proc)
        try:
            proc.communicate(timeout=10)  # collect the exit status; a detached child may still hold a pipe open
        except (subprocess.TimeoutExpired, OSError, ValueError):
            pass
        raise
    finally:
        with _LIVE_LOCK:
            _LIVE.discard(proc)
    return proc.returncode, out, err


def sha256_of(*paths):
    h = hashlib.sha256()
    for p in paths:
        h.update(Path(p).read_bytes())
    return h.hexdigest()


def grade_once(session, attempt_id, attempt_path, run, model, claude, grades=None, reference=None):
    """Grade one attempt once. Returns the record appended to grades.jsonl."""
    ref_file = Path(reference or EVAL / "reference") / (session + ".json")
    record = {"session": session, "attempt": attempt_id, "run": run, "model": model,
              "reference_sha256": sha256_of(ref_file) if ref_file.exists() else None,
              "rubric_sha256": sha256_of(ROOT / "rubric" / "SCORING.md", ROOT / "rubric" / "GRADING.md",
                                         ROOT / "grader_notes" / (session + ".md"))}
    tmp = Path(tempfile.mkdtemp(prefix="mi-grade-")).resolve()  # macOS: /var is a link to /private/var
    try:
        app = tmp / "app"
        shutil.copytree(str(ROOT), str(app), ignore=skip)
        subprocess.run([sys.executable, "build_data.py"], cwd=str(app), check=True, capture_output=True, timeout=300)
        dest = app / "userdata" / "attempts" / session
        dest.mkdir(parents=True)
        shutil.copy2(str(attempt_path), str(dest / attempt_path.name))
        runs_log = attempt_path.with_suffix(".runs.jsonl")
        if runs_log.exists():
            shutil.copy2(str(runs_log), str(dest / runs_log.name))

        cmd = [claude, "-p", REQUEST.format(session=session), "--output-format", "json",
               "--no-session-persistence", "--strict-mcp-config", "--permission-mode", "dontAsk",
               "--append-system-prompt", SYSTEM_NOTE,
               "--allowedTools", *ALLOWED_TOOLS, "--disallowedTools", *DENIED_TOOLS]
        if model:
            cmd += ["--model", model]
        started = time.time()
        exit_code, stdout, stderr = run_cli(cmd, str(app), grading_env(), SECONDS)
        record["wall_seconds"] = round(time.time() - started, 1)
        record["exit_code"] = exit_code
        try:
            summary = json.loads(stdout)
        except ValueError:
            summary = {}
            record["error"] = scrub((stderr or stdout)[-500:], app, tmp)
        reply = summary.get("result", "")
        record["reply_scores"] = parse_reply(reply)
        record["permission_denials"] = [
            {"tool": d.get("tool_name"),
             "input": scrub(str((d.get("tool_input") or {}).get("command") or d.get("tool_input")), app, tmp)[:300]}
            for d in summary.get("permission_denials") or []]
        usage = summary.get("usage") or {}
        record.update({
            "turns": summary.get("num_turns"),
            "duration_ms": summary.get("duration_ms"),
            "cost_usd": round(summary["total_cost_usd"], 3) if isinstance(summary.get("total_cost_usd"), (int, float)) else None,
            "input_tokens": usage.get("input_tokens"),
            "cache_read_tokens": usage.get("cache_read_input_tokens"),
            "cache_write_tokens": usage.get("cache_creation_input_tokens"),
            "output_tokens": usage.get("output_tokens"),
        })
        score_file = dest / (attempt_id + ".score.md")
        out_dir = (grades or GRADES) / session / attempt_id
        out_dir.mkdir(parents=True, exist_ok=True)
        if score_file.exists():
            # written in userdata/attempts/<session>/ (3 folders down) and kept in out_dir: point its links back up
            try:
                depth = len(out_dir.resolve().relative_to(ROOT).parts)
            except ValueError:
                depth = 3
            text = scrub(score_file.read_text(encoding="utf-8"), app, tmp).replace("](../../../", "](" + "../" * depth)
            (out_dir / "run-{}.score.md".format(run)).write_text(text, encoding="utf-8")
            record["score_file"] = True
        else:
            record["score_file"] = False
        record["reviews_written"] = sorted(p.name for p in (app / "userdata" / "reviews").glob("*.md")) \
            if (app / "userdata" / "reviews").exists() else []
    except subprocess.TimeoutExpired:
        record["error"] = "timed out after {} s".format(SECONDS)
    finally:
        shutil.rmtree(str(tmp), ignore_errors=True)
    return record


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--runs", type=int, default=3, help="gradings per attempt (default 3)")
    ap.add_argument("--first-run", type=int, default=1, help="number the first new grading this (default 1)")
    ap.add_argument("--model", default="", help="model for claude -p (default: the CLI's default)")
    ap.add_argument("--jobs", type=int, default=3, help="gradings at once (default 3)")
    ap.add_argument("--only", nargs="*", default=[], help="attempt ids to grade (default: all)")
    ap.add_argument("--list", action="store_true", help="list the attempts and exit")
    ap.add_argument("--out", default=str(GRADES), help="folder for the score files and grades.jsonl (default eval/v2/grades)")
    ap.add_argument("--reference", default=str(EVAL / "v2" / "reference"),
                    help="folder of the reference files to record a hash of (default eval/v2/reference)")
    a = ap.parse_args(argv)

    todo = [t for t in attempts() if not a.only or t[1] in a.only]
    if a.list:
        for session, attempt_id, _ in todo:
            print(session, attempt_id)
        return 0
    if not todo:
        print("no attempts under eval/attempts/", file=sys.stderr)
        return 1
    claude = os.environ.get("CLAUDE_BIN") or shutil.which("claude")
    if not claude:
        print("the Claude Code CLI is not on PATH; set CLAUDE_BIN", file=sys.stderr)
        return 1
    version = subprocess.run([claude, "--version"], capture_output=True, text=True).stdout.strip()
    jobs = [(s, i, p, r) for s, i, p in todo for r in range(a.first_run, a.first_run + a.runs)]
    grades = Path(a.out)
    grades.mkdir(parents=True, exist_ok=True)
    log = grades / "grades.jsonl"
    print("{} gradings with {} ({} at once)".format(len(jobs), version, a.jobs), flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as pool:
        futures = [pool.submit(grade_once, s, i, p, r, a.model, claude, grades, a.reference) for s, i, p, r in jobs]
        try:
            for done, fut in enumerate(concurrent.futures.as_completed(futures), 1):
                rec = fut.result()
                rec["cli"] = version
                with log.open("a", encoding="utf-8") as fh:
                    fh.write(json.dumps(rec, sort_keys=True) + "\n")
                print("[{}/{}] {} run {}: {} ({} s){}".format(
                    done, len(jobs), rec["attempt"], rec["run"], rec.get("reply_scores") or "no score",
                    rec.get("wall_seconds"), "  ERROR " + rec["error"][:120] if rec.get("error") else ""), flush=True)
        except KeyboardInterrupt:
            # Each CLI has its own process session, so Ctrl+C does not reach it: stop the ones running, start no more.
            for fut in futures:
                fut.cancel()
            stopped = stop_live()
            print("stopped; {} grading{} still running {} ended and not recorded".format(
                stopped, "" if stopped == 1 else "s", "was" if stopped == 1 else "were"), file=sys.stderr)
            return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
