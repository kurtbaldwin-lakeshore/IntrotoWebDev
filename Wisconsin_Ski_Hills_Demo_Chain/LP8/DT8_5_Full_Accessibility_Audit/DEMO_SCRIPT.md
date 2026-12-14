# DT 8.5 — Full Accessibility Audit

**Goal:** Run the six-step audit on the finished site. The code does not change.

**Work in:** `LP8/DT8_5_Full_Accessibility_Audit/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 8.4 Final (identical to this DT's starter)
**You should end with:** `LP8/DT8_5_Full_Accessibility_Audit/final` (the same files as starter: this lesson changes no code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Validate the HTML on every page

**Say:** Step 1 of 6. Use validator.w3.org on each page.

**Do:** No code. validator.w3.org > each page.

**Check:** Every page: zero errors.

## Step 2 — Validate the CSS

**Say:** Step 2. jigsaw.w3.org/css-validator with css/style.css.

**Do:** No code. jigsaw.w3.org/css-validator.

**Check:** Zero errors.

## Step 3 — Check contrast

**Say:** Step 3. Check the nav, hero, buttons, and footer text in WebAIM.

**Do:** No code. Check key colors in WebAIM Contrast Checker.

**Check:** All pairs 4.5:1 or higher.

## Step 4 — Run Lighthouse

**Say:** Step 4. Lighthouse > Accessibility on the live GitHub Pages URL.

**Do:** No code. DevTools > Lighthouse > Accessibility.

**Check:** Score 90 or higher.

## Step 5 — Keyboard and screen reader checks

**Say:** Steps 5 and 6. Tab through everything. Then turn on VoiceOver or NVDA and listen to the headings list.

**Do:** No code. Tab through the site, then use the screen reader's headings list.

**Check:** Everything reachable and announced.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 9.1 starts from this Final.
