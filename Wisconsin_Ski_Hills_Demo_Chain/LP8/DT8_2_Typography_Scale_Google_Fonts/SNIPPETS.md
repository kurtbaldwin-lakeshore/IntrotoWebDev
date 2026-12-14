# DT 8.2 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the Google Fonts links

`conditions.html`

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

`css/style.css`

```
/* ===== BASE & TYPOGRAPHY ===== */
body {
  font-family: var(--font-body);
  font-size: 1rem;
  background-color: var(--color-bg);
  color: var(--color-text);
}
```

`gallery.html`

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

`hills.html`

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

`index.html`

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

`lessons.html`

```
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

## Step 2 — Set the type scale

`css/style.css`

```
h1 {
  font-size: 2.5rem;
  text-align: center;
}

h2 {
  font-size: 1.8rem;
}

h3 {
  font-size: 1.3rem;
}
```

## Step 3 — Update the font stacks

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
  --font-heading: 'Playfair Display', Georgia, serif;
  --font-body: 'Open Sans', Arial, Helvetica, sans-serif;
}
```

## Step 4 — Set line-height

`css/style.css`

```
/* ===== BASE & TYPOGRAPHY ===== */
body {
  font-family: var(--font-body);
  font-size: 1rem;
  line-height: 1.6;
  background-color: var(--color-bg);
  color: var(--color-text);
}

h1, h2, h3 {
  font-family: var(--font-heading);
  color: var(--color-primary);
  line-height: 1.25;
}
```

## Step 5 — Add the container pattern

`conditions.html`

```
<div class="container">
```

`conditions.html`

```
</div>
```

`conditions.html`

```
<div class="container">
```

`conditions.html`

```
</div>
```

`conditions.html`

```
<div class="container">
```

`conditions.html`

```
</div>
```

`css/style.css`

```
/* ===== LAYOUT ===== */
.container {
  max-width: 1100px;
  margin: 0 auto;
  padding: 0 1.5rem;
}

footer p {
  font-size: 0.875rem;
  margin: 0.25rem 0;
}
```

`gallery.html`

```
<div class="container">
```

`gallery.html`

```
</div>
```

`gallery.html`

```
<div class="container">
```

`gallery.html`

```
</div>
```

`gallery.html`

```
<div class="container">
```

`gallery.html`

```
</div>
```

`hills.html`

```
<div class="container">
```

`hills.html`

```
</div>
```

`hills.html`

```
<div class="container">
```

`hills.html`

```
</div>
```

`hills.html`

```
<div class="container">
```

`hills.html`

```
</div>
```

`index.html`

```
<div class="container">
```

`index.html`

```
</div>
```

`index.html`

```
<div class="container">
```

`index.html`

```
</div>
```

`index.html`

```
<div class="container">
```

`index.html`

```
</div>
```

`lessons.html`

```
<div class="container">
```

`lessons.html`

```
</div>
```

`lessons.html`

```
<div class="container">
```

`lessons.html`

```
</div>
```

`lessons.html`

```
<div class="container">
```

`lessons.html`

```
</div>
```
