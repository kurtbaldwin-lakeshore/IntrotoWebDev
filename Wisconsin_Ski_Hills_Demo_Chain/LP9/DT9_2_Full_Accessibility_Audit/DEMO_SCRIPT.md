# DT 9.2 — Second Pass: Auditing a Responsive Site

**Goal:** Re-run the audit after going responsive and fix what broke.

**Work in:** `LP9/DT9_2_Full_Accessibility_Audit/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 9.1 Final (identical to this DT's starter)
**You should end with:** `LP9/DT9_2_Full_Accessibility_Audit/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Open the pages in the Device Toolbar

**Say:** Check each page at 375px and 320px. Responsive CSS changes your site, so the earlier audit is out of date.

**Do:** No code. DevTools > Device Toolbar > 375px, then 320px.

**Check:** You see every page at phone width.

## Step 2 — Find the overflow

**Say:** Conditions page: the six-column table pushes the whole page sideways. That fails Reflow (WCAG 1.4.10).

**Do:** No code. Open conditions.html at 320px.

**Check:** Horizontal scrollbar on Conditions.

## Step 3 — Wrap the conditions table

**Say:** Reuse the wrapper from DT 9.1.

**Do:**

**In `conditions.html`, add after line 30 (`<p>Check base depth, lift operations, and grooming updates before you `):**

```html
<div class="table-wrapper">
```

**In `conditions.html`, add after line 69 (`</table>`):**

```html
</div>
```

- Re-indent `conditions.html` (Format Document / Prettier).

**Check:** Table scrolls in its own box.

## Step 4 — Re-test

**Say:** Test again at 320px and zoom to 400%.

**Do:** No code. Re-check at 320px and 400% zoom.

**Check:** No sideways page scroll.

## Step 5 — Keyboard check at 375px

**Say:** Tab through the nav and the form at phone width. Focus rings stay visible and the skip link works.

**Do:** No code. Tab through at 375px.

**Check:** Focus stays visible.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 9.3 starts from this Final.
