# DT 9.1 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Confirm the viewport tag

`(demo)`

```
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

## Step 2 — Keep images inside their boxes

`css/style.css`

```
/* ===== RESPONSIVE ===== */
img {
  max-width: 100%;
  height: auto;
  display: block;
}
```

## Step 3 — Wrap the table

`css/style.css`

```
.table-wrapper {
  overflow-x: auto;
}
```

`hills.html`

```
<div class="table-wrapper">
```

`hills.html`

```
</div>
```

## Step 4 — Stack the gallery on small screens

`css/style.css`

```
/* ===== GALLERY LAYOUT ===== */
.gallery-grid {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
```

## Step 5 — Add a media query

`css/style.css`

```
@media (min-width: 768px) {
  h1 {
    font-size: 2.75rem;
  }

  .gallery-grid {
    flex-direction: row;
  }
}
```
