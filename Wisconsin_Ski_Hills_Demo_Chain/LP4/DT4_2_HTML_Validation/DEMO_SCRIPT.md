# DT 4.2 — HTML Validation

**Goal:** Use the W3C validator, read an error, and fix it. The code is the same before and after.

**Work in:** `LP4/DT4_2_HTML_Validation/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 4.1 Final (identical to this DT's starter)
**You should end with:** `LP4/DT4_2_HTML_Validation/final` (the same files as starter: this lesson changes no code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Validate the clean page

**Say:** Paste the page into validator.w3.org. A good page says "No errors." That is the target for every page.

**Do:** No code. validator.w3.org > Validate by Direct Input.

**Check:** Green banner.

## Step 2 — Break something on purpose

**Say:** Delete one closing li tag. Humans miss this; the validator does not.

**Do (demo only, not saved in Final):**

```
<ul>
  <li>Cascade Mountain &mdash; Portage
  <li>Tyrol Basin &mdash; Mount Horeb</li>
</ul>
```

**Check:** Page may still look okay. That is the danger.

## Step 3 — Read the error message

**Say:** Read the line number and the message. Start with the first error, because one mistake often causes the ones after it.

**Do:** No code. Read the first error and click its line number.

**Check:** Validator reports the line.

## Step 4 — Fix and re-validate

**Say:** Put the tag back. Re-run. Fixing one error often clears several.

**Do (demo only, not saved in Final):**

```
<li>Cascade Mountain &mdash; Portage</li>
```

**Check:** Green banner again.

## Step 5 — Validate every page

**Say:** Every page must pass, not just index.html. This is the habit that avoids lost points later.

**Do:** No code. Validate hills, conditions, gallery, and lessons.

**Check:** All five pages pass.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 4.3 starts from this Final.
