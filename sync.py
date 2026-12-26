#!/usr/bin/env python3
"""Copies nec-core from the skills repo into this one and builds nec-core.skill. See SYNC.md.
Usage: python3 sync.py [path to the skills repo, default ../skills]. Does not commit or push."""
import os, shutil, subprocess, sys, tempfile, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); LIMIT = 200
ONLY_HERE = {"SYNC.md", "sync.py", "CLAUDE.md", "LICENSE"}          # never overwritten or deleted
ONLY_SOURCE = {"tests", "tools", "verification"}                     # never copied
NOTICE = """
> **Generated copy for claude.ai. Do not edit here.** Change nec-core in
> [augustov58/skills](https://github.com/augustov58/skills), then follow [SYNC.md](SYNC.md).
> `tests/`, `tools/` and `verification/` are only in that repo.
"""
def git(d, *a): return subprocess.run(["git", "-C", d, *a], check=True, capture_output=True, text=True).stdout
def tracked(d): return [f for f in git(d, "ls-files", "-z").split("\0") if f]

repo = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "skills"))
src = os.path.join(repo, "skills", "electrical", "nec-core")
if not os.path.isfile(os.path.join(src, "SKILL.md")): sys.exit(f"ERROR: no nec-core at {src}")
if git(src, "status", "--porcelain", "--", ".").strip(): sys.exit("ERROR: nec-core in the skills repo has uncommitted changes")
files = [f for f in tracked(src) if f.split("/")[0] not in ONLY_SOURCE]
if set(files) & ONLY_HERE: sys.exit(f"ERROR: these names are reserved for this repo: {sorted(set(files) & ONLY_HERE)}")
packed = files + ["LICENSE"]
if len(packed) > LIMIT: sys.exit(f"ERROR: {len(packed)} files; claude.ai accepts {LIMIT}. Nothing was changed. See SYNC.md.")

for f in tracked(HERE):                                              # drop what the source no longer has
    if f not in files and f not in ONLY_HERE and os.path.exists(os.path.join(HERE, f)): os.remove(os.path.join(HERE, f))
for f in files:
    d = os.path.join(HERE, f); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(os.path.join(src, f), d)
for f in ("README.md", "AGENTS.md"):                                 # notice under the first heading
    p = os.path.join(HERE, f)
    with open(p, encoding="utf-8", newline="") as h: head, rest = h.read().split("\n", 1)
    with open(p, "w", encoding="utf-8", newline="") as h: h.write(head + "\n" + NOTICE + rest)

out = os.path.join(os.path.dirname(HERE), "nec-core.skill")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(packed): z.write(os.path.join(HERE, f), "nec-core/" + f)
with tempfile.TemporaryDirectory() as t:                             # the package must work on its own
    zipfile.ZipFile(out).extractall(t)
    subprocess.run([sys.executable, os.path.join(t, "nec-core", "scripts", "nec.py"), "lookup", "310.16", "size=500"], check=True, stdout=subprocess.DEVNULL)
print(f"Synced from skills@{git(src, 'rev-parse', '--short', 'HEAD').strip()}: {len(packed)} files. Built {out}")
print("Next: review, commit and push (SYNC.md, step 4), then save nec-core.skill on claude.ai.")
