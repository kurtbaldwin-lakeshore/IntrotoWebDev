# DT 8.1 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add a file header comment

`css/style.css`

```
/* Wisconsin Ski Hills & Winter Trails Guide — css/style.css */
```

## Step 2 — Define the properties in :root

`css/style.css`

```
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

## Step 3 — Replace the repeated values with var()

`css/style.css`

```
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

`css/style.css`

```
/* ===== FIGURES ===== */
figure {
  background-color: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: 6px;
  padding: 1rem;
  margin: 0;
}
```

`css/style.css`

```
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

## Step 4 — Change one value and watch

`(demo)`

```
:root {
  --color-primary: #7A1F1F; /* try it, then change it back to #0B3D54 */
}
```
