# DT 3.2 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the skip link

`index.html`

```
<a href="#main" class="skip-link">Skip to main content</a>
```

## Step 2 — Build the navigation list

`index.html`

```
<div class="site-header">
  <nav>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="hills.html">Ski Hills</a></li>
      <li><a href="conditions.html">Conditions</a></li>
      <li><a href="gallery.html">Gallery</a></li>
      <li><a href="lessons.html">Lessons</a></li>
    </ul>
  </nav>
</div>
```

## Step 3 — Mark the current page

`index.html`

```
<li><a href="index.html" aria-current="page">Home</a></li>
```

## Step 4 — Give the main content an id

`index.html`

```
<div id="main">
```

`index.html`

```
</div>
```

## Step 5 — Copy the structure to every page

`conditions.html`

```
<a href="#main" class="skip-link">Skip to main content</a>
<div class="site-header">
  <nav>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="hills.html">Ski Hills</a></li>
      <li><a href="conditions.html" aria-current="page">Conditions</a></li>
      <li><a href="gallery.html">Gallery</a></li>
      <li><a href="lessons.html">Lessons</a></li>
    </ul>
  </nav>
</div>
<div id="main">
```

`conditions.html`

```
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

`gallery.html`

```
<a href="#main" class="skip-link">Skip to main content</a>
<div class="site-header">
  <nav>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="hills.html">Ski Hills</a></li>
      <li><a href="conditions.html">Conditions</a></li>
      <li><a href="gallery.html" aria-current="page">Gallery</a></li>
      <li><a href="lessons.html">Lessons</a></li>
    </ul>
  </nav>
</div>
<div id="main">
```

`gallery.html`

```
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

`hills.html`

```
<a href="#main" class="skip-link">Skip to main content</a>
<div class="site-header">
  <nav>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="hills.html" aria-current="page">Ski Hills</a></li>
      <li><a href="conditions.html">Conditions</a></li>
      <li><a href="gallery.html">Gallery</a></li>
      <li><a href="lessons.html">Lessons</a></li>
    </ul>
  </nav>
</div>
<div id="main">
```

`hills.html`

```
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

`lessons.html`

```
<a href="#main" class="skip-link">Skip to main content</a>
<div class="site-header">
  <nav>
    <ul>
      <li><a href="index.html">Home</a></li>
      <li><a href="hills.html">Ski Hills</a></li>
      <li><a href="conditions.html">Conditions</a></li>
      <li><a href="gallery.html">Gallery</a></li>
      <li><a href="lessons.html" aria-current="page">Lessons</a></li>
    </ul>
  </nav>
</div>
<div id="main">
```

`lessons.html`

```
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```
