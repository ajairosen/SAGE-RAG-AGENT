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

---

*(Next entries will be added as we use new commands in upcoming sessions.)*
