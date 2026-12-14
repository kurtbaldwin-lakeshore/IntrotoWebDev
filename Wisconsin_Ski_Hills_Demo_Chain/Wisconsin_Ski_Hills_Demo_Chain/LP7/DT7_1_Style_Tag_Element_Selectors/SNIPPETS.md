# DT 7.1 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Move the inline styles into a style block

`gallery.html`

```
<figure>
```

`gallery.html`

```
<figure>
```

`gallery.html`

```
<figure>
```

`index.html`

```
<style>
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

  h1 {
    font-size: 2.25rem;
    text-align: center;
  }

  h2 {
    font-size: 1.6rem;
  }

  p {
    line-height: 1.6;
  }

  span {
    font-weight: 700;
    font-style: italic;
  }

  figure {
    border: 1px solid #CBD5E1;
    border-radius: 6px;
    padding: 1rem;
  }
</style>
```

`index.html`

```
<body>
```

`index.html`

```
<h1>Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
<p>Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
<p>Season: <span>late November through March</span>.</p>
```

`index.html`

```
<h2>Featured Winter Highlights</h2>
<p>Three Wisconsin hills stand out this season.</p>
```

`index.html`

```
<p>Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

`index.html`

```
<h2>Planning Order</h2>
<p>Work through these steps before you head out.</p>
```

`index.html`

```
<figure>
```

`lessons.html`

```
<h1>Ski &amp; Snowboard Lesson Inquiry</h1>
```

## Step 2 — Create css/style.css

`css/style.css`

```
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

h1 {
  font-size: 2.25rem;
  text-align: center;
}

h2 {
  font-size: 1.6rem;
}

p {
  line-height: 1.6;
}

span {
  font-weight: 700;
  font-style: italic;
}

figure {
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
}
```

## Step 3 — Link it and remove the style block

`index.html`

```
<link rel="stylesheet" href="css/style.css">
```

## Step 4 — Link it on every page

`conditions.html`

```
<link rel="stylesheet" href="css/style.css">
```

`gallery.html`

```
<link rel="stylesheet" href="css/style.css">
```

`hills.html`

```
<link rel="stylesheet" href="css/style.css">
```

`lessons.html`

```
<link rel="stylesheet" href="css/style.css">
```

## Step 5 — Add section comments to the CSS

`css/style.css`

```
/* ===== BASE STYLES ===== */
body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1rem;
  background-color: #F7FBFC;
  color: #1E2D3D;
}
```

`css/style.css`

```
/* ===== FIGURES ===== */
figure {
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
}
```
