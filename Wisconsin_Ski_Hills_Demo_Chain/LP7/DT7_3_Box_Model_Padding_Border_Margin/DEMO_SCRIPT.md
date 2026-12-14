# DT 7.3 — The Box Model

**Goal:** Space things out with padding, border, and margin.

**Work in:** `LP7/DT7_3_Box_Model_Padding_Border_Margin/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 7.2 Final (identical to this DT's starter)
**You should end with:** `LP7/DT7_3_Box_Model_Padding_Border_Margin/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the box-sizing reset

**Say:** Make padding count inside the width. It is the first rule in every stylesheet.

**Do:**

**In `css/style.css`, add at the top of the file:**

```css
/* ===== BOX-SIZING RESET ===== */
*, *::before, *::after {
  box-sizing: border-box;
}
```

**Check:** Layout feels more predictable.

## Step 2 — Pad and border the tables

**Say:** Padding is inside the border and margin is outside. Cells need room.

**Do:**

**In `css/style.css`, add after the rule that starts `figure {`:**

```css
/* ===== TABLES ===== */
table {
  width: 100%;
  border-collapse: collapse;
}

th, td {
  border: 1px solid #CBD5E1;
  padding: 0.65rem 0.9rem;
  text-align: left;
}

thead th {
  background-color: #0B3D54;
  color: #FFFFFF;
}
```

**Check:** Table cells have breathing room.

## Step 3 — Turn figures into cards

**Say:** margin separates the cards from the surrounding text.

**Do:**

**In `css/style.css`, replace:**

```css
/* ===== FIGURES ===== */
figure {
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
}
```

**with:**

```css
/* ===== FIGURES ===== */
figure {
  background-color: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
  margin: 1.5rem 0;
}
```

**Check:** Pictures look like cards.

## Step 4 — Center the main content

**Say:** Set a max-width and margin 0 auto. Auto margins split the leftover space.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== PAGE LAYOUT ===== */
#main {
  max-width: 900px;
  margin: 0 auto;
  padding: 0 1rem;
}
```

**Check:** Content is centered and not too wide.

## Step 5 — Inspect the box in DevTools

**Say:** Hover over the box diagram in the Computed tab. It shows content, padding, border, and margin.

**Do:** No code. DevTools > Elements > Computed tab.

**Check:** Colored box layers highlight on the page.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 7.4 starts from this Final.
