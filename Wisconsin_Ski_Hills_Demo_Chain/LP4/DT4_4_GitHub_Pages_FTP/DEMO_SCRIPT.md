# DT 4.4 — GitHub Pages & FTP

**Goal:** Publish the site. The code is the same; the page goes live.

**Work in:** `LP4/DT4_4_GitHub_Pages_FTP/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 4.3 Final (identical to this DT's starter)
**You should end with:** `LP4/DT4_4_GitHub_Pages_FTP/final` (the same files as starter: this lesson changes no code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Check the links and paths

**Say:** Everything must use relative links with lowercase names. Hosts are case-sensitive: Images/ is not images/.

**Do:** No code. Click each link and confirm each image loads.

**Check:** No broken links locally.

## Step 2 — Commit your work

**Say:** Make sure everything is committed before you publish.

**Do (demo only, not saved in Final):**

```
git status
git add .
git commit -m "Prepare site for publishing"
```

**Check:** git status is clean.

## Step 3 — Push to GitHub

**Say:** Push sends your commits to GitHub.

**Do (demo only, not saved in Final):**

```
git remote add origin https://github.com/YOUR-USERNAME/ski-guide.git
git branch -M main
git push -u origin main
```

**Check:** Files appear in the repository.

## Step 4 — Turn on GitHub Pages

**Say:** Repository Settings > Pages > Deploy from branch > main. It takes a minute.

**Do:** No code. Settings > Pages > Branch: main > Save.

**Check:** A live address appears.

## Step 5 — Open the live site

**Say:** HTTPS is automatic. Click through all pages on the live address to confirm images and links work.

**Do:** No code. Open https://YOUR-USERNAME.github.io/ski-guide/

**Check:** Live site matches local.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 5.1 starts from this Final.
