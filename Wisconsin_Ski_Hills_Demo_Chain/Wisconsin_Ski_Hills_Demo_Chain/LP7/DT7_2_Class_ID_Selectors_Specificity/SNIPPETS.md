# DT 7.2 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add class attributes in the HTML

`gallery.html`

```
<div class="gallery-grid">
```

`gallery.html`

```
</div>
```

`index.html`

```
<p>Season: <span class="season">late November through March</span>.</p>
```

## Step 2 — Style the classes

`css/style.css`

```
/* ===== CLASSES & IDS ===== */
.season {
  color: #C04020;
}

.gallery-grid {
  background-color: #EAF6F8;
}
```

## Step 3 — Style an ID

`css/style.css`

```
#comparison {
  color: #0D7A8A;
}
```

## Step 4 — Add hover and focus together

`css/style.css`

```
/* ===== LINKS & FOCUS ===== */
a:hover,
a:focus-visible {
  color: #C04020;
  text-decoration: underline;
}
```

## Step 5 — Add a global focus outline

`css/style.css`

```
*:focus-visible {
  outline: 3px solid #C04020;
  outline-offset: 2px;
}
```
