# How this repo is maintained

**Do not edit the skill files here.** This repo is a generated copy of
`skills/electrical/nec-core` in [augustov58/skills](https://github.com/augustov58/skills), packaged for
claude.ai, which accepts at most 200 files per skill. A change made only here is lost at the next sync.
This applies to people and to AI agents.

| | augustov58/skills | this repo |
|---|---|---|
| Role | source: every change starts here | copy, for claude.ai |
| Contents | everything | without `tests/`, `tools/`, `verification/` |
| Only here | | `SYNC.md`, `sync.py`, `CLAUDE.md`, and the notice at the top of `README.md` and `AGENTS.md` |

## Flow

1. Change nec-core in `skills` on a branch, following its `AGENTS.md`. Run the tests **there**, from
   `skills/electrical/nec-core` (they are not in this repo):

   ```bash
   python3 -m unittest discover -s tests
   python3 tools/scan_crosscheck.py verification/scan_blind_2023
   ```

2. Merge that branch to `main` in `skills`.
3. With both repos cloned side by side, run this from the folder that holds them:

   ```bash
   git -C skills checkout main && git -C skills pull
   git -C nec-core-claude-ai checkout main && git -C nec-core-claude-ai pull
   python3 nec-core-claude-ai/sync.py
   ```

   `sync.py` copies the files, puts the notices back, checks the 200-file limit, runs one lookup, and
   builds `nec-core.skill` next to the two repos. It does not commit or push.

4. Review, commit and push. Name the source commit so the copy can be traced:

   ```bash
   cd nec-core-claude-ai
   git diff --stat
   git add -A
   git commit -m "sync: nec-core from skills@$(git -C ../skills rev-parse --short HEAD)"
   git push origin main
   ```

5. On claude.ai, save `nec-core.skill` over the installed skill, then start a new chat. Pushing to GitHub
   does not update the installed skill.

If `sync.py` reports more than 200 files, leave more development files out of the package, or merge rule
cards. Never drop a table or a rule card to get under the limit.

If the skills repo is not in `../skills`, pass its path: `python3 sync.py /path/to/skills`.
