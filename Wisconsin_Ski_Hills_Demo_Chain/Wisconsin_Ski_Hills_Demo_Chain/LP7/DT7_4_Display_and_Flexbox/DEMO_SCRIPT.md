# DT 7.4 — display & Flexbox

**Goal:** Turn the nav list into a nav bar.

**Work in:** `LP7/DT7_4_Display_and_Flexbox/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 7.3 Final (identical to this DT's starter)
**You should end with:** `LP7/DT7_4_Display_and_Flexbox/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Make the nav a flex row

**Say:** display: flex on the parent puts its children side by side. list-style: none removes bullets.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== NAVIGATION ===== */
nav ul {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  list-style: none;
  margin: 0;
  padding: 0;
}
```

**Check:** Links sit in a row.

## Step 2 — Make each link a block

**Say:** display: block makes the whole padded area clickable, not just the words.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
nav a {
  display: block;
  padding: 0.5rem 0.9rem;
}
```

**Check:** Links have a larger click area.

## Step 3 — Center the nav

**Say:** justify-content works along the main axis and align-items works across it.

**Do:**

**In `css/style.css`, replace:**

```css
/* ===== NAVIGATION ===== */
nav ul {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  list-style: none;
  margin: 0;
  padding: 0;
}
```

**with:**

```css
/* ===== NAVIGATION ===== */
nav ul {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 1rem;
  list-style: none;
  margin: 0;
  padding: 0;
}
```

**Check:** Links are centered.

## Step 4 — Lay out the gallery with flex

**Say:** The same flex trick gives you a row of pictures.

**Do:**

**In `css/style.css`, replace:**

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

**with:**

```css
/* ===== FIGURES ===== */
figure {
  background-color: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
  margin: 0;
}
```

**In `css/style.css`, add at the end of the file:**

```css
/* ===== GALLERY LAYOUT ===== */
.gallery-grid {
  display: flex;
  gap: 1.5rem;
}

.gallery-grid figure {
  flex: 1;
  margin: 0;
}
```

**Check:** Gallery pictures sit side by side.

## Step 5 — Show display: none

**Say:** display: none removes the element from the page and from screen readers. Use it with care.

**Do (demo only, not saved in Final):**

```
nav {
  display: none; /* try it, then remove it */
}
```

**Check:** Element disappears.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 8.1 starts from this Final.
