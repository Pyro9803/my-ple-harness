#!/usr/bin/env python3
"""Runs dev tasks through agy_solo.py two at a time until the five-hour quota of the account runs out, and grades the files
each stage left with the kit's own `eval/run.py --artifacts`.

  cd ../ple && uv run python ../my-ple-harness/scripts/agy_round.py --out <new folder> --stop-utc 11:14 [--model ...]

The task list is fixed here and the order comes from a hash, so nobody picks tasks by how they look or by their score:
every dev task graded by code alone (no judge is paid for), those never used to develop a harness first. Each task started
gets a row in <out>/rows.tsv, whether it finishes or not. A task is not started below --min-quota or near the stop time.
"""

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
PLE = HERE.parents[1] / "ple"
sys.path.insert(0, str(PLE))
sys.path.insert(0, str(PLE / "eval"))
import run as kit  # noqa: E402
import yaml  # noqa: E402

SEED = "agy-20261214:"
USED = {"heat-rejection-life-cycle-cost", "seismic-diaphragm-shear", "data-hall-device-takeoff"}
TASKS = pathlib.Path.home() / ".cache" / "plebench" / "agy-round" / "tasks"
LOCK = threading.Lock()


def order(tasks):
  ids = [t["id"] for t in tasks if t["grading"] == "checks"]
  return sorted(ids, key=lambda i: (i in USED, hashlib.sha256((SEED + i).encode()).hexdigest()))


def quota():
  r = subprocess.run([os.path.expanduser("~/.local/bin/agy"), "usage"], stdin=subprocess.DEVNULL, capture_output=True, text=True)
  m = re.search(r"^Gemini Models\tFive Hour[^\t]*\t(\d+)%", r.stdout, re.M)
  return int(m.group(1)) if m else None


def say(out, text):
  with LOCK, open(out / "round.log", "a", encoding="utf-8") as f:
    f.write(f"{datetime.datetime.now(datetime.timezone.utc):%H:%M:%S} {text}\n")


def deliver(spec, work, target):
  """Copies the task's deliverables out of a saved work archive to `target`, at their absolute paths; returns how many."""
  n = 0
  with tarfile.open(work) as tar:
    for m in tar:
      path = "/" + m.name.removeprefix("./")
      if m.isfile() and ".." not in path.split("/") and any(
          path == d or d.endswith("/") and path.startswith(d) for d in spec["deliverables"]):
        f = target / path[1:]
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(tar.extractfile(m).read())
        n += 1
  return n


def entry_file(model):
  """agy-entry's submission.yaml, naming the model that did the work: the kit copies that name into results.json."""
  text = (HERE.parent / "agy-entry" / "submission.yaml").read_text()
  text = re.sub(r"^name: .*$", "name: agy-dev", text, flags=re.M)
  return re.sub(r"^model_api: .*$", "model_api: google-cloud/" + re.sub(r"-(low|medium|high)$", "", model), text, flags=re.M)


def grade(out, spec, stage, work, model):
  """The reward and the grader's files for the deliverables in one saved work archive."""
  # Not under runs/: git ignores it, which the kit refuses for an entry, and its default ACL hides every new file from
  # the grader's own user, so the checker could not read its grade back.
  tmp = pathlib.Path(tempfile.mkdtemp(prefix="agy-grade-"))
  entry, graded = tmp / "entry", tmp / "out"
  dest = entry / "artifacts" / spec["id"]
  (dest / "files").mkdir(parents=True)
  (entry / "submission.yaml").write_text(entry_file(model))
  final = work.parent / f"final_{stage}.md"
  (dest / "final_message.md").write_text(final.read_text() if final.exists() else "")
  if not deliver(spec, work, dest / "files"):
    return "no deliverable"
  with open(out / spec["id"] / f"grade_{stage}.log", "w") as log:
    subprocess.run(["uv", "run", "python", "eval/run.py", "--artifacts", str(entry), "--tasks", spec["id"], "--tasks-dir", str(TASKS),
                    "--out", str(graded)],
                   cwd=PLE, stdin=subprocess.DEVNULL, stdout=log, stderr=log)
  res = out / spec["id"] / f"grade_{stage}"
  shutil.rmtree(res, ignore_errors=True)
  if graded.is_dir():
    shutil.copytree(graded, res, symlinks=True)
  shutil.rmtree(tmp, ignore_errors=True)
  try:
    return round(json.loads((res / "artifacts" / "manifest.json").read_text())["tasks"][spec["id"]]["reward"], 4)
  except (OSError, KeyError, ValueError, TypeError):
    for found in res.rglob("verifier/reward.txt"):
      return round(float(found.read_text()), 4)
    for found in res.rglob("verifier/reward.json"):
      return round(float(json.loads(found.read_text())["reward"]), 4)
    return "not graded, see log"


def one(spec, a, stop):
  out = a.out
  q = quota()
  if (q is not None and q < a.min_quota) or time.time() > stop - a.min_left * 60:
    say(out, f"not started {spec['id']}: quota {q}%")
    return
  task = a.tasks / spec["id"]
  image = kit.task_image(task)
  workdir = kit.task_toml(task).get("environment", {}).get("workdir") or "/"
  minutes = min(a.minutes, int((stop - time.time()) / 60))
  say(out, f"start {spec['id']} quota {q}% minutes {minutes}")
  d = out / spec["id"] / "run"
  with open(out / f"{spec['id']}.solo.log", "w") as log:
    subprocess.run([sys.executable, str(HERE / "agy_solo.py"), "--model", a.model, "--image", image, "--workdir", workdir,
                    "--instruction", str(task / "instruction.md"), "--minutes", str(minutes), "--out", str(d),
                    *(["--after-solve", str(a.after_solve.resolve() / spec["id"] / "run")] if a.after_solve else [])],
                   stdin=subprocess.DEVNULL, stdout=log, stderr=log)
  result = json.loads((d / "result.json").read_text()) if (d / "result.json").exists() else {}
  say(out, f"ran {spec['id']} quota {quota()}% {json.dumps(result)}")
  record(out, spec, d, result, a.model)


def record(out, spec, d, result, model):
  """Shows the last stage's deliverables in <run>/artifacts, then grades what each stage left."""
  last = next((w for w in (d / f"work_{s}.tar.gz" for s in ("last", "fix", "check", "audit", "solve")) if w.exists()), None)
  if last:
    shutil.rmtree(d / "artifacts", ignore_errors=True)
    deliver(spec, last, d / "artifacts")
  scores = {s: grade(out, spec, s, d / f"work_{s}.tar.gz", model) if (d / f"work_{s}.tar.gz").exists() else ""
            for s in ("solve", "audit", "check", "fix")}
  if result.get("exit") or result.get("error"):
    scores["last"] = grade(out, spec, "last", d / "work_last.tar.gz", model)
  row = [spec["id"], *[str(scores[s]) for s in ("solve", "audit", "check", "fix")], str(scores.get("last", "")),
         str(result.get("minutes")), str(result.get("error") or result.get("exit")), json.dumps(result.get("foreign_tools"))]
  with LOCK, open(out / "rows.tsv", "a", encoding="utf-8") as f:
    f.write("\t".join(row) + "\n")
  say(out, f"graded {spec['id']} {scores}")


def main():
  p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  p.add_argument("--out", type=pathlib.Path)
  p.add_argument("--stop-utc")
  p.add_argument("--model", default="gemini-4-hydrogen-medium")
  p.add_argument("--minutes", type=int, default=120)
  p.add_argument("--min-quota", type=int, default=6)
  p.add_argument("--min-left", type=int, default=45)
  p.add_argument("--skip", type=int, default=0, help="tasks at the head of the order that an earlier round ran")
  p.add_argument("--limit", type=int, default=99)
  p.add_argument("--leave-out", nargs="*", default=[], help="tasks to pass over; the round's log names them")
  p.add_argument("--only", nargs="*", help="run these tasks in this order, as EXPERIMENTS.md named them before the run")
  p.add_argument("--grade", metavar="TASK", help="grade one finished task of the round --out again")
  p.add_argument("--after-solve", type=pathlib.Path, metavar="ROUND", help="run only the check, on what the solve stages of this finished round left")
  p.add_argument("--prepare", action="store_true", help="print the order, download the tasks and build their images")
  a = p.parse_args()
  dev = yaml.safe_load((PLE / "eval" / "dev_set.yaml").read_text())
  specs = {t["id"]: t for t in dev["tasks"]}
  todo = order(dev["tasks"])
  if a.prepare:
    print("\n".join(todo))
    token = os.environ.get("HF_TOKEN")
    rev = dev["tasks_revision"]
    root = pathlib.Path.home() / ".cache" / "plebench" / "agy-round"
    kit.download_tasks(dev["tasks_repo"], rev, todo, root, token)
    for t in todo:
      same = kit.tree_sha256(root / "tasks" / t) == specs[t]["sha256"]
      print(t, "digest ok" if same else "DIGEST DIFFERS", kit.task_image(root / "tasks" / t), flush=True)
    return
  a.out = a.out.resolve()
  if a.grade:
    d = a.out / a.grade / "run"
    result = json.loads((d / "result.json").read_text())
    record(a.out, specs[a.grade], d, result, result["model"])
    return
  a.out.mkdir(parents=True)
  a.tasks = TASKS
  todo = [t for t in todo[a.skip:a.skip + a.limit] if t not in a.leave_out]
  if a.only:
    todo = [t for t in a.only if t in order(dev["tasks"])]
  say(a.out, f"tasks {todo} left out {a.leave_out}")
  h, m = map(int, a.stop_utc.split(":"))
  stop = datetime.datetime.now(datetime.timezone.utc).replace(hour=h, minute=m, second=0).timestamp()
  shutil.copytree(HERE.parent / "agy-entry", a.out / "code" / "agy-entry", ignore=shutil.ignore_patterns("__pycache__"))
  shutil.copy(HERE / "agy_solo.py", a.out / "code")
  (a.out / "rows.tsv").write_text("task\tsolve\taudit\tcheck\tfix\tlast\tminutes\terror\tforeign_tools\n")
  with concurrent.futures.ThreadPoolExecutor(2) as pool:
    for f in [pool.submit(one, specs[t], a, stop) for t in todo]:
      if f.exception():
        say(a.out, f"FAILED {f.exception()!r}")
  say(a.out, f"END quota {quota()}%")


if __name__ == "__main__":
  main()
