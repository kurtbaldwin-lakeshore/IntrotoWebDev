# DT 7.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the box-sizing reset

`css/style.css`

```
/* ===== BOX-SIZING RESET ===== */
*, *::before, *::after {
  box-sizing: border-box;
}
```

## Step 2 — Pad and border the tables

`css/style.css`

```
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

## Step 3 — Turn figures into cards

`css/style.css`

```
/* ===== FIGURES ===== */
figure {
  background-color: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
  margin: 1.5rem 0;
}
```

## Step 4 — Center the main content

`css/style.css`

```
/* ===== PAGE LAYOUT ===== */
#main {
  max-width: 900px;
  margin: 0 auto;
  padding: 0 1rem;
}
```
