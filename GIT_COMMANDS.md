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

*(Next entries will be added as we use new commands in upcoming sessions.)*
