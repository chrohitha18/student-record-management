# Git Workflow

Run these commands from the project folder.

## Check changes

```bash
git status
git diff
```

## Add and commit a feature

Example after testing the add-student feature:

```bash
git add main.py manager.py
git commit -m "Implement add student feature"
git push origin main
```

Use a separate meaningful commit after each tested feature.

## Useful commands

```bash
git log --oneline
git pull origin main
git status
```

A commit saves a snapshot in local Git history. `git push` uploads committed changes to GitHub so the guide can review them.
