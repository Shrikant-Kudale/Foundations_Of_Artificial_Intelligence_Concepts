#!/usr/bin/env python3
"""Interactive backdated Git commit pipeline for Foundations-of-Artificial-Intelligence-Concepts.

Creates 2-5 (configurable) commits per day for Day-01 .. Day-30 (2025-06-01 .. 2025-06-30),
with sorted daytime timestamps in the +05:30 time zone, then optionally pushes to origin/main.
Run it from anywhere:  python backdate_commit_pipeline.py
"""
import os
import json
import random
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TZ = "+05:30"
TIMEOUT = 15            # seconds allowed for every local git command
PUSH_TIMEOUT = 300      # network push gets more time than local commands
START = datetime(2025, 6, 1)
DAYS = 30
ROOT_FILES = ["README.md", "repo_metadata.json", "backdate_commit_pipeline.py"]
NOTES = [
    "Reviewed the walkthrough and tightened the wording.",
    "Added a reminder to trace the example by hand before running it.",
    "Clarified the complexity discussion.",
    "Double-checked the formulas against textbook notation.",
    "Noted a few edge cases worth testing.",
]


def log(msg=""):
    print(msg, flush=True)


def git(*args, env=None, timeout=TIMEOUT, check=True):
    """Run one git command inside ROOT with a timeout and return the CompletedProcess."""
    cmd = ["git", *args]
    try:
        res = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True,
                             text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Timed out after {timeout}s: {' '.join(cmd)}")
    if check and res.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)} failed: {(res.stderr or res.stdout).strip()}")
    return res


def setup_repo():
    """Remove a stale lock, initialise the repo on 'main' if needed, ensure identity."""
    lock = ROOT / ".git" / "index.lock"
    if lock.exists():
        lock.unlink()
        log("Removed stale .git/index.lock")
    if not (ROOT / ".git").exists():
        git("init")
        git("branch", "-M", "main", check=False)
        git("symbolic-ref", "HEAD", "refs/heads/main", check=False)
        log("Initialised a new repository on branch main")
    for key in ("user.name", "user.email"):
        if not git("config", key, check=False).stdout.strip():
            value = ""
            while not value:
                value = input(f"Git {key} is not set. Enter a value: ").strip()
            git("config", key, value)


def ask_int(prompt, default):
    raw = input(f"{prompt} [default {default}]: ").strip()
    try:
        return max(1, int(raw)) if raw else default
    except ValueError:
        log(f"Not a number, using {default}")
        return default


def configure_remote():
    url = ""
    while not url:
        url = input("Empty GitHub repository URL: ").strip()
    if "origin" in git("remote", check=False).stdout.split():
        git("remote", "set-url", "origin", url)
    else:
        git("remote", "add", "origin", url)
    log(f"Remote origin -> {url}")


def commit_times(day_date, n):
    """n sorted, distinct daytime timestamps (09:00-20:59) on the given date."""
    minutes = sorted(random.sample(range(9 * 60, 21 * 60), n))
    return [day_date.replace(hour=m // 60, minute=m % 60, second=random.randint(0, 59))
            for m in minutes]


def plan_stages(day_dir, n, first_day):
    """Split the day's files over n commits; surplus commits become README revisions."""
    files = [f"{day_dir}/ai_agent.py", f"{day_dir}/metadata.json", f"{day_dir}/README.md"]
    if first_day:
        files = ROOT_FILES + files
    chunks = [[] for _ in range(n)]
    for i, f in enumerate(files):
        idx = i if n >= len(files) else i * n // len(files)
        chunks[idx].append(f)
    return chunks


def commit(paths, message, when):
    git("add", "--", *paths)
    stamp = when.strftime("%Y-%m-%dT%H:%M:%S") + TZ
    env = {**os.environ, "GIT_AUTHOR_DATE": stamp, "GIT_COMMITTER_DATE": stamp}
    git("commit", "-m", message, env=env)


def main():
    log("=== Backdated commit pipeline: Foundations of AI Concepts ===")
    setup_repo()
    configure_remote()
    low = ask_int("Minimum commits per day", 2)
    high = max(low, ask_int("Maximum commits per day", 5))
    summary, failures = [], 0
    for i in range(DAYS):
        day_date = START + timedelta(days=i)
        day_dir = f"Day-{i + 1:02d}"
        meta = json.loads((ROOT / day_dir / "metadata.json").read_text(encoding="utf-8"))
        n = random.randint(low, high)
        times = commit_times(day_date, n)
        chunks = plan_stages(day_dir, n, i == 0)
        log(f"[{day_dir}] {day_date:%Y-%m-%d} - {n} commit(s): {meta['topic']}")
        done = 0
        for k in range(n):
            message = meta["commit_messages"][k % len(meta["commit_messages"])]
            paths = chunks[k]
            if not paths:  # extra commit: append a clean revision note to the day's README
                paths = [f"{day_dir}/README.md"]
                note = NOTES[k % len(NOTES)]
                with open(ROOT / paths[0], "a", encoding="utf-8") as fh:
                    fh.write(f"\n> Revision note ({day_date:%Y-%m-%d}): {note}\n")
            try:
                commit(paths, message, times[k])
                done += 1
                log(f"   {times[k]:%H:%M:%S}  {message}")
            except RuntimeError as exc:
                failures += 1
                log(f"   ! commit failed: {exc}")
        summary.append((day_dir, f"{day_date:%Y-%m-%d}", done,
                        f"{times[0]:%H:%M}", f"{times[-1]:%H:%M}"))
    log("\nDay      Date        Commits  First  Last")
    log("-" * 42)
    for row in summary:
        log(f"{row[0]:<8} {row[1]:<11} {row[2]:<8} {row[3]:<6} {row[4]}")
    log("-" * 42)
    log(f"Total commits: {sum(r[2] for r in summary)}  |  failures: {failures}")
    if input("Push all commits to origin main now? [y/N]: ").strip().lower() == "y":
        try:
            res = git("push", "-u", "origin", "main", timeout=PUSH_TIMEOUT)
            log(res.stdout + res.stderr)
            log("Push complete.")
        except RuntimeError as exc:
            log(f"Push failed: {exc}")
    else:
        log("Skipped push. Run 'git push -u origin main' when you are ready.")


if __name__ == "__main__":
    main()
