# DT 3.2 — Multi-Page Navigation

**Goal:** Build the nav and skip link once, then copy them to every page.

**Work in:** `LP3/DT3_2_MultiPage_Navigation/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 3.1 Final (identical to this DT's starter)
**You should end with:** `LP3/DT3_2_MultiPage_Navigation/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the skip link

**Say:** This is the first thing a keyboard user reaches. It jumps over the nav to the content. Press Tab on a fresh page to show it. It is hidden by CSS later; for now it is just a link.

**Do:**

**In `index.html`, add after line 8 (`<body>`):**

```html
<a href="#main" class="skip-link">Skip to main content</a>
```

**Check:** Link appears at the very top.

## Step 2 — Build the navigation list

**Say:** nav is a navigation landmark. Inside is a ul of links. Navigation is a list of links, so we mark it up as a list.

**Do:**

**In `index.html`, add after line 9 (`<a href="#main" class="skip-link">Skip to main content</a>`):**

```html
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

**Check:** Five links in a bulleted list.

## Step 3 — Mark the current page

**Say:** aria-current="page" tells screen readers which link is the current page. We style it in CSS later.

**Do:**

**In `index.html`, replace:**

```html
<li><a href="index.html">Home</a></li>
```

**with:**

```html
<li><a href="index.html" aria-current="page">Home</a></li>
```

**Check:** Same page, no visible change.

## Step 4 — Give the main content an id

**Say:** The skip link points at #main, so the content area needs id="main". This wrapper becomes main in the next lesson.

**Do:**

**In `index.html`, add after line 20 (`</div>`):**

```html
<div id="main">
```

**In `index.html`, add after line 59 (`<p>Planning a trip? Read the <a href="https://www.travelwisconsin.com/`):**

```html
</div>
```

- Re-indent `index.html` (Format Document / Prettier).

**Check:** Click the skip link and the page jumps to the content.

## Step 5 — Copy the structure to every page

**Say:** Copy the skip link, nav, wrapper, and footer to each page. Move aria-current to that page's own link each time.

**Do:**

**In `conditions.html`, add after line 8 (`<body>`):**

```html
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

**In `conditions.html`, add after line 50 (`<p>Sample conditions shown. Check each hill&rsquo;s website for live s`):**

```html
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

- Re-indent `conditions.html` (Format Document / Prettier).

**In `gallery.html`, add after line 8 (`<body>`):**

```html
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

**In `gallery.html`, add after line 22 (`</figure>`):**

```html
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

- Re-indent `gallery.html` (Format Document / Prettier).

**In `hills.html`, add after line 8 (`<body>`):**

```html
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

**In `hills.html`, add after line 39 (`</table>`):**

```html
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

- Re-indent `hills.html` (Format Document / Prettier).

**In `lessons.html`, add after line 8 (`<body>`):**

```html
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

**In `lessons.html`, add after line 10 (`<p>Submit your skill level and preferred Wisconsin ski hill.</p>`):**

```html
</div>
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
  <p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
</div>
```

- Re-indent `lessons.html` (Format Document / Prettier).

**Check:** Click through all five pages.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 3.3 starts from this Final.
