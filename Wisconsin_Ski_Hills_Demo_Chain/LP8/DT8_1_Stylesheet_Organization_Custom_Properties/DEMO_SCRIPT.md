# DT 8.1 — Stylesheet Organization & Custom Properties

**Goal:** Move repeated colors and fonts into CSS custom properties.

**Work in:** `LP8/DT8_1_Stylesheet_Organization_Custom_Properties/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 7.4 Final (identical to this DT's starter)
**You should end with:** `LP8/DT8_1_Stylesheet_Organization_Custom_Properties/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add a file header comment

**Say:** A header comment names the project. Section comments split the file.

**Do:**

**In `css/style.css`, add at the top of the file:**

```css
/* Wisconsin Ski Hills & Winter Trails Guide — css/style.css */
```

**Check:** No visual change.

## Step 2 — Define the properties in :root

**Say:** --name: value; defines a variable. :root means the whole page.

**Do:**

**In `css/style.css`, add after the rule that starts `*, *::before, *::after {`:**

```css
/* ===== CSS CUSTOM PROPERTIES ===== */
:root {
  --color-primary: #0B3D54;
  --color-secondary: #0D7A8A;
  --color-accent: #C04020;
  --color-bg: #F7FBFC;
  --color-surface: #FFFFFF;
  --color-text: #1E2D3D;
  --color-muted: #475569;
  --color-border: #CBD5E1;
  --color-tint: #EAF6F8;
  --font-heading: Georgia, "Times New Roman", serif;
  --font-body: Arial, Helvetica, sans-serif;
}
```

**Check:** No visual change.

## Step 3 — Replace the repeated values with var()

**Say:** var(--color-primary) reads the value. Change a variable once and every rule that uses it updates.

**Do:**

**In `css/style.css`, replace:**

```css
/* ===== BASE STYLES ===== */
body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1rem;
  background-color: #F7FBFC;
  color: #1E2D3D;
}

h1, h2, h3 {
  font-family: Georgia, "Times New Roman", serif;
  color: #0B3D54;
}
```

**with:**

```css
/* ===== BASE STYLES ===== */
body {
  font-family: var(--font-body);
  font-size: 1rem;
  background-color: var(--color-bg);
  color: var(--color-text);
}

h1, h2, h3 {
  font-family: var(--font-heading);
  color: var(--color-primary);
}
```

**In `css/style.css`, replace:**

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

**with:**

```css
/* ===== FIGURES ===== */
figure {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 6px;
  padding: 1rem;
  margin: 0;
}
```

**In `css/style.css`, replace:**

```css
th, td {
  border: 1px solid #CBD5E1;
  padding: 0.65rem 0.9rem;
  text-align: left;
}

thead th {
  background-color: #0B3D54;
  color: #FFFFFF;
}

/* ===== CLASSES & IDS ===== */
.season {
  color: #C04020;
}

.gallery-grid {
  background-color: #EAF6F8;
}

#comparison {
  color: #0D7A8A;
}

/* ===== LINKS & FOCUS ===== */
a:hover,
a:focus-visible {
  color: #C04020;
  text-decoration: underline;
}

*:focus-visible {
  outline: 3px solid #C04020;
  outline-offset: 2px;
}
```

**with:**

```css
th, td {
  border: 1px solid var(--color-border);
  padding: 0.65rem 0.9rem;
  text-align: left;
}

thead th {
  background-color: var(--color-primary);
  color: #FFFFFF;
}

/* ===== CLASSES & IDS ===== */
.season {
  color: var(--color-accent);
}

.gallery-grid {
  background-color: var(--color-tint);
}

#comparison {
  color: var(--color-secondary);
}

/* ===== LINKS & FOCUS ===== */
a:hover,
a:focus-visible {
  color: var(--color-accent);
  text-decoration: underline;
}

*:focus-visible {
  outline: 3px solid var(--color-accent);
  outline-offset: 2px;
}
```

**Check:** Site looks identical.

## Step 4 — Change one value and watch

**Say:** Change --color-primary and watch every use update. Then change it back.

**Do (demo only, not saved in Final):**

```
:root {
  --color-primary: #7A1F1F; /* try it, then change it back to #0B3D54 */
}
```

**Check:** Colors change everywhere at once.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 8.2 starts from this Final.
