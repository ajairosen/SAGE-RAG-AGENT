# Git Commands Log

A running log of git commands we use in this project, what they do, and when we used them.
Updated after each session.

---

## Session 0 — Repo setup (before first commit)

| Command | Use case |
|---|---|
| `git init` | Turns the current folder into a git repository. Only needed if you start locally first instead of cloning from GitHub. |
| `git clone <url>` | Downloads a repo from GitHub onto your machine, already connected to the remote. **This is what you'll use** after creating the "Sage" repo on GitHub — clone it into this folder instead of using `git init`. |
| `git remote -v` | Shows which GitHub repo your local folder is connected to. Good for double-checking after cloning. |
| `git status` | Shows what's changed, what's staged, and what branch you're on. Run this constantly — it's your "where am I" command. |
| `git add <file>` | Stages a file (marks it ready to be committed). Use `git add .` to stage everything changed. |
| `git commit -m "message"` | Saves a snapshot of staged changes with a description. One commit = one logical change. |
| `git push -u origin main` | Uploads your commits to GitHub. The `-u` links your local `main` branch to GitHub's `main` so future pushes can just be `git push`. |
| `git pull` | Downloads and merges changes from GitHub into your local branch. Run this before starting new work, in case something changed remotely. |
| `git log --oneline` | Shows a short history of commits. Useful to see what's been done so far. |

---

## Session 0 — Branching (for our 3-developer simulation)

| Command | Use case |
|---|---|
| `git branch` | Lists all local branches, and shows which one you're currently on (marked with `*`). |
| `git checkout -b <branch-name>` | Creates a new branch and switches to it. You'll use this for each "developer" task, e.g. `git checkout -b dev1-ingestion`. |
| `git checkout <branch-name>` | Switches to an existing branch without creating one. |
| `git merge <branch-name>` | Merges another branch into the branch you're currently on. We'll usually do this through a GitHub Pull Request instead of locally, to practice the real workflow. |
| `git branch -d <branch-name>` | Deletes a local branch once it's been merged and you no longer need it. |

---

## Session 1 — First feature branch → PR → merge cycle (Dev 1: project setup)

| Command | Use case |
|---|---|
| `git checkout -b <branch-name>` | Used to start Dev 1's task: `git checkout -b dev1-project-setup`. Creates and switches to a new branch so work happens in isolation from `main`. |
| `git add <file(s)>` | Staged the new `.gitignore` and `sage/` folder before committing. |
| `git commit -m "message"` | Saved the staged changes as a commit on the feature branch. |
| `git push -u origin <branch-name>` | Pushed the feature branch (not `main`) to GitHub so a Pull Request could be opened from it. |
| *(GitHub UI)* Pull Request | Not a git command, but the core workflow step: opens a review before code reaches `main`. Created from the "Compare & pull request" banner GitHub shows after a branch push. |
| *(GitHub UI)* Merge pull request | Merges the PR's branch into `main` on GitHub itself, and (optionally) deletes the now-merged remote branch. |
| `git checkout main` | Switched back to `main` after the PR merged, to pick up the merged changes. |
| `git pull` | Pulled the newly merged commit from GitHub down into the local `main` branch. |
| `git fetch --prune` | Syncs your local view of remote branches, removing references to branches that were deleted on GitHub (e.g. after a PR merge deletes the remote branch). Without `--prune`, git keeps showing a stale `remotes/origin/<branch>` that no longer exists. |
| `git branch -d <branch-name>` | Deletes a local branch once it's merged and no longer needed — cleanup after the feature branch's remote copy is gone. |

---

## Sessions 2 & 3 — Dev 2 (ingestion) and Dev 3 (LLM) cycles

No new commands introduced — these two tasks repeated the exact same branch → add → commit → push → PR → review → merge → `checkout main` → `pull` → `branch -d` cycle from Session 1. That repetition is the point: this is the everyday loop for shipping any small change, not a one-off for Dev 1's task.

One gap noticed: after merging a PR on GitHub, clicking "Delete branch" there doesn't remove it from your local list automatically — `git fetch --prune` is what cleans up stale `remotes/origin/<branch>` references locally. If you forget to click delete on GitHub itself, the remote branch just sits there harmlessly; delete it from the GitHub UI whenever you want the branch list tidy.

| Command | Use case |
|---|---|
| `git push origin --delete <branch-name>` | Deletes a branch on GitHub directly from the terminal, instead of using the GitHub UI's trash icon. Used to clean up `dev2-ingestion` and `dev3-llm-integration` after they'd already been merged. |

---

## Session 4 — Engineered merge conflict (Sprint 2: combining retrieval + generation)

This session deliberately created two branches (`dev-a-retrieval-endpoint`, `dev-b-generation-endpoint`) from the *same* commit on `main`, where both edited the same part of `sage/app/main.py`. Merging the first branch was clean; merging the second produced a real conflict. Here's every command involved and why.

| Command | Use case |
|---|---|
| `git checkout main` then `git checkout -b <branch>` (done twice, from the same starting commit) | This is *how* a conflict gets created in the first place: two branches forking from one point and editing the same lines, with neither branch aware of the other's change. Not a special command — just the ordinary way branches are made, used deliberately here. |
| `git fetch origin` | Downloads the latest commits/refs from GitHub without touching your working files or current branch. Used here to make sure the local repo knew about Branch A's merge before attempting to merge `main` into Branch B. |
| `git merge origin/main` (run while sitting on `dev-b-generation-endpoint`) | Merges another branch (here, the remote-tracking copy of `main`) into whatever branch you're currently on. This is the command that actually produced the conflict, because both `main` (via Branch A) and the current branch (Branch B) had changed the same lines in `sage/app/main.py`. |
| *(manual step)* Reading conflict markers | `<<<<<<< HEAD` down to `=======` is **your current branch's version**; `=======` down to `>>>>>>> origin/main` is **the other side's version** (whatever you're merging in). Git can't know which lines should "win," so it leaves both in the file for a human to decide. Resolving a conflict means editing the file by hand to keep, combine, or rewrite the colliding sections, then deleting the marker lines themselves (`<<<<<<<`, `=======`, `>>>>>>>`). |
| `git add <file>` (after manually resolving) | Same staging command as always, but here it has a second meaning during a merge: it also tells Git "this file's conflict is resolved." |
| `git commit` (no `-m`) | During a merge, Git pre-fills a commit message for you (e.g. "Merge remote-tracking branch...") and opens your default text editor so you can review/edit it. Running plain `git commit` (not `git commit -m "..."`) is what triggers that editor. |
| Vim basics: `Esc` then `:wq` then Enter | Git's default commit-message editor is Vim, which has separate "insert" (typing) and "normal" (command) modes. `Esc` ensures you're in normal mode, and `:wq` means "write (save) and quit." This is purely a Vim skill, not a git one, but it's unavoidable until you configure a different editor. |
| `git config --global core.editor "notepad"` | One-time setting that changes which text editor git opens for commit messages — e.g. swapping Vim for Notepad, if Vim's keybindings aren't worth learning right now. |
| `git log --oneline --graph` | Shows commit history as a visual graph: `*` is a commit, `|` is a line of history, and `\`/`/` show branches diverging or merging. A diamond shape (branch splits then rejoins) is the visual signature of "two branches forked from one point and were later reconciled" — exactly what this session's conflict looked like. |
| `git branch -d <branch-name>` ×2, `git push origin --delete <branch-name>` ×2 | Final cleanup — same commands as Session 1/3, just run for both engineered branches once their PRs were merged. |

**The actual mistake made and recovered from this session:** while resolving the conflict, a merge-tool UI (GitHub's web "Resolve conflicts" button, or a VS Code merge editor action) was clicked by accident and wiped out *both* branches' code, leaving `main.py` back at its original skeleton — while Git still correctly tracked the file as "staged, part of an unfinished merge." Nothing was lost because the merge wasn't committed yet: the fix was simply to rewrite the correct resolved content into the file again and re-stage it before running `git commit`. Lesson: **a merge conflict isn't resolved until you `git commit` the result** — anything can still be edited right up to that point.

---

*(Next entries will be added as we use new commands in upcoming sessions.)*
