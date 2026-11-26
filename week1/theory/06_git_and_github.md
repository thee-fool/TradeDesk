# 6. Git and GitHub in 10 Minutes

> **Session 3, end · ≈10 min**

You'll submit every assignment through a **private GitHub repo**, and the final project is a repo. You need five commands.

---

## 6.1 What Git is

- **Git** keeps the history of your project: every saved version (*commit*), who made it and why. You can go back to any of them.
- **GitHub** hosts Git repositories online so you can back them up, share them, and work in a team.
- A **repository (repo)** is a project folder tracked by Git.

## 6.2 One-time setup

```bash
git config --global user.name  "Your Name"
git config --global user.email "you@example.com"
```

On GitHub: **New repository → Private →** add a README. To push from your laptop you'll need to sign in: the simplest route is the [GitHub CLI](https://cli.github.com/) (`gh auth login`) or GitHub Desktop.

## 6.3 The daily loop

```bash
git clone https://github.com/<you>/tradedesk-week1.git   # once: download the repo
cd tradedesk-week1

# ...edit files / save notebooks...

git status                       # what changed?
git add week1/assignment.ipynb   # stage the files you want in the next commit
git commit -m "Add SMA strategy and backtest"   # save a version with a message
git push                         # upload to GitHub
```

`git pull` downloads changes others pushed. Pull before you start working if you share the repo with your pod.

Good commit messages say **what and why** in a few words: "Fix look-ahead: shift signal before multiplying", not "update".

## 6.4 From Colab

Colab can save straight to GitHub: **File → Save a copy in GitHub**, pick your repo and branch, write a commit message. That's enough for Weeks 1–2. From Week 3 you'll work locally, so learn the command line too.

## 6.5 `.gitignore` and secrets

A `.gitignore` file lists things Git should never track. This repo's `.gitignore` already excludes data caches, `.env` and checkpoint folders.

**Never commit API keys.** From Week 2 you'll have Groq/Gemini keys. They go in a `.env` file (ignored by Git) and are loaded in code. Bots scan public GitHub for leaked keys within minutes. If you commit one by accident, **revoke the key** in the provider's console; deleting the commit isn't enough, because the history keeps it.

## 6.6 Notebooks and Git

Notebook files store outputs (tables, plots) inside them, which makes diffs noisy and files large. Before committing: **Runtime → Restart and run all** (to make sure it works), then you may clear outputs if your mentor asks. Assignment notebooks should be committed *with* outputs so reviewers can see your results.

## 6.7 Check yourself

1. What's the difference between `git add` and `git commit`?
2. You changed three files but only want to commit one. How?
3. You pushed a file containing an API key. What's the first thing you do?

<details><summary>Answers</summary>

1. `add` stages changes (chooses what goes in); `commit` saves the staged changes as a version.
2. `git add <that-file>` then `git commit`; the other two stay unstaged.
3. Revoke/rotate the key in the provider's console immediately. Then clean up the repo.

</details>
