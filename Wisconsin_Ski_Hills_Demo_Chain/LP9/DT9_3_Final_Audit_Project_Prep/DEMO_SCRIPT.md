# DT 9.3 — Final Audit & Project Preparation

**Goal:** Run the final audit checklist. The code does not change.

**Work in:** `LP9/DT9_3_Final_Audit_Project_Prep/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 9.2 Final (identical to this DT's starter)
**You should end with:** `LP9/DT9_3_Final_Audit_Project_Prep/final` (the same files as starter: this lesson changes no code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Open all five pages

**Say:** Check every page, not just the home page.

**Do:** No code. Open every page.

**Check:** All pages load.

## Step 2 — Check the content is all there

**Say:** Lists, images, table, form: nothing missing.

**Do:** No code. Click through every page.

**Check:** All earlier work is present.

## Step 3 — Check the stylesheet link

**Say:** The link tag must be on every page.

**Do (demo only, not saved in Final):**

```
<link rel="stylesheet" href="css/style.css">
```

**Check:** Every page is styled.

## Step 4 — Check the navigation

**Say:** Each page marks its own link with aria-current. The skip link reaches #main.

**Do:** No code. Press Tab on a fresh page and click the skip link.

**Check:** Skip link and current page both work.

## Step 5 — Tab through the full site

**Say:** Unplug the mouse. Every link, button, and field is reachable with a visible ring.

**Do:** No code. Tab through each page.

**Check:** No keyboard trap.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
