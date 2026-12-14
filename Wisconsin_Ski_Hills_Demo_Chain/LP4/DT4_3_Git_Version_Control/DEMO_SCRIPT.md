# DT 4.3 — Git & Version Control

**Goal:** Make a change and save it in Git history.

**Work in:** `LP4/DT4_3_Git_Version_Control/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 4.2 Final (identical to this DT's starter)
**You should end with:** `LP4/DT4_3_Git_Version_Control/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Start a repository

**Say:** git init creates the history. The first commit is the starting point we can always go back to.

**Do (demo only, not saved in Final):**

```
git init
git add .
git commit -m "Add multi-page ski guide"
```

**Check:** git log shows one commit.

## Step 2 — Make a real edit

**Say:** Give the home page a clearer title. Page titles should say which page you are on, and the site name.

**Do:**

**In `index.html`, replace:**

```html
<title>Wisconsin Ski Hills &amp; Winter Trails Guide</title>
```

**with:**

```html
<title>Home &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
```

**Check:** Browser tab shows "Home — ..."

## Step 3 — Check status

**Say:** git status shows what changed. Modified files are in red.

**Do (demo only, not saved in Final):**

```
git status
```

**Check:** index.html is listed as modified.

## Step 4 — Stage the change

**Say:** git add chooses what goes into the next commit.

**Do (demo only, not saved in Final):**

```
git add .
```

**Check:** index.html turns green.

## Step 5 — Commit with a clear message

**Say:** The message says what changed and why. "stuff" is not a commit message. Commits spread over time show real work.

**Do (demo only, not saved in Final):**

```
git commit -m "Give home page a descriptive title"
git log --oneline
```

**Check:** git log --oneline shows two commits.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 4.4 starts from this Final.
