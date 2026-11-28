"""Daily update: run both notebooks -> compress -> push data to GitHub.

Run by Windows Task Scheduler every day at 21:00 (Egypt time).
Stops by itself after LAST_DAY. Writes a log to logs/.
"""
import datetime as dt
import os
import subprocess
import sys
import time

BASE = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE)
LAST_DAY = dt.date(2026, 12, 15)          # last day the job runs

NOTEBOOKS = [
    "Season data - statsperform- 15-11-2025 - wcu17.ipynb",   # 1) event data -> World Cup U17.xlsx
    "Season player stats - 20-04-2025 - wcu17.ipynb",         # 2) player stats -> Player Season Stats xlsx
]
EVENTS_XLSX = "World Cup U17.xlsx"
STATS_XLSX = "Player Season Stats - World Cup U17.xlsx"
EVENTS_GZ = "World Cup U17.csv.gz"
PUSH_FILES = [EVENTS_GZ, STATS_XLSX]

os.makedirs("logs", exist_ok=True)
LOG = os.path.join("logs", f"run_{dt.datetime.now():%Y-%m-%d_%H%M}.log")


def log(msg):
    line = f"[{dt.datetime.now():%H:%M:%S}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def run(cmd):
    log("$ " + " ".join(cmd))
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (p.stdout or "") + (p.stderr or "")
    if out.strip():
        log(out.strip()[-3000:])
    return p.returncode


def fail(msg):
    log("FAILED: " + msg)
    sys.exit(1)


def main():
    if dt.date.today() > LAST_DAY:
        log(f"Past {LAST_DAY}, nothing to do. You can delete the scheduled task.")
        return
    started = time.time()

    # 1) run the notebooks in order (copies with outputs go to logs/, originals untouched)
    for nb in NOTEBOOKS:
        log(f"Running notebook: {nb}")
        rc = run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
                  "--ExecutePreprocessor.timeout=-1", "--output-dir", "logs", nb])
        if rc != 0:
            fail(f"notebook failed: {nb} (see log). Nothing was pushed.")
        out = EVENTS_XLSX if nb == NOTEBOOKS[0] else STATS_XLSX
        if not os.path.exists(out) or os.path.getmtime(out) < started:
            fail(f"{out} was not updated by the notebook. Nothing was pushed.")

    # 2) compress event data
    if run([sys.executable, "compress.py"]) != 0:
        fail("compress.py failed. Nothing was pushed.")

    # 3) commit + push only the data files
    run(["git", "add"] + PUSH_FILES)
    if run(["git", "diff", "--cached", "--quiet"]) == 0:
        log("No data changes, nothing to push.")
        return
    if run(["git", "commit", "-m", f"Daily data update {dt.date.today()}"]) != 0:
        fail("git commit failed")
    if run(["git", "push"]) != 0:
        fail("git push failed (check GitHub login)")
    log("Done. Streamlit will redeploy automatically.")


if __name__ == "__main__":
    main()
