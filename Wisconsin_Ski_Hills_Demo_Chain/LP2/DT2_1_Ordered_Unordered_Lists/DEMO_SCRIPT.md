# DT 2.1 — Ordered & Unordered Lists

**Goal:** Add a bulleted list with a nested list, and a numbered list.

**Work in:** `LP2/DT2_1_Ordered_Unordered_Lists/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 1.4 Final (identical to this DT's starter)
**You should end with:** `LP2/DT2_1_Ordered_Unordered_Lists/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add an unordered list of ski hills

**Say:** Use ul when order does not matter. Every item is an li, and only li goes directly inside ul.

**Do:**

**In `index.html`, add after line 16 (`<p>Three Wisconsin hills stand out this season.</p>`):**

```html
<ul>
  <li>Granite Peak &mdash; Wausau
  </li>
  <li>Cascade Mountain &mdash; Portage</li>
  <li>Tyrol Basin &mdash; Mount Horeb</li>
</ul>
```

**Check:** Three bullets under the highlights text.

## Step 2 — Nest a list inside Granite Peak

**Say:** The nested ul goes inside the li, before its closing tag. That is the rule students miss most.

**Do:**

**In `index.html`, add after line 18 (`<li>Granite Peak &mdash; Wausau`):**

```html
<ul>
  <li>Wide groomed cruisers</li>
  <li>Terrain park features</li>
</ul>
```

**Check:** Two indented sub-bullets under Granite Peak.

## Step 3 — Add an ordered list for trip planning

**Say:** Use ol when order matters. The browser does the numbering for you.

**Do:**

**In `index.html`, add after line 31 (`<p>Work through these steps before you head out.</p>`):**

```html
<ol>
  <li>Check current snow and grooming reports</li>
  <li>Review vertical drop and trail difficulty</li>
  <li>Book lessons or rentals in advance</li>
</ol>
```

**Check:** Numbered steps under Planning Order.

## Step 4 — Refresh and compare

**Say:** Point out bullets, nested bullets, and numbers. Screen readers announce "list, 3 items" before reading them.

**Do:** No code. Refresh and point out the bullets, nested bullets, and numbers.

**Check:** Lists render as expected.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 2.2 starts from this Final.
