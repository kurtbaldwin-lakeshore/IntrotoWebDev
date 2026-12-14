# DT 7.4 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Make the nav a flex row

`css/style.css`

```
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

## Step 2 — Make each link a block

`css/style.css`

```
nav a {
  display: block;
  padding: 0.5rem 0.9rem;
}
```

## Step 3 — Center the nav

`css/style.css`

```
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

## Step 4 — Lay out the gallery with flex

`css/style.css`

```
/* ===== FIGURES ===== */
figure {
  background-color: #FFFFFF;
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
  margin: 0;
}
```

`css/style.css`

```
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

## Step 5 — Show display: none

`(demo)`

```
nav {
  display: none; /* try it, then remove it */
}
```
