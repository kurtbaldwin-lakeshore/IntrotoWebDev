# DT 8.2 — Typography Scale & Google Fonts

**Goal:** Load web fonts, set a type scale, and center content with a container.

**Work in:** `LP8/DT8_2_Typography_Scale_Google_Fonts/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 8.1 Final (identical to this DT's starter)
**You should end with:** `LP8/DT8_2_Typography_Scale_Google_Fonts/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the Google Fonts links

**Say:** The font link goes in the head, before your stylesheet. Load only the weights you use.

**Do:**

**In `conditions.html`, add after line 6 (`<title>Conditions &mdash; Wisconsin Ski Hills &amp; Winter Trails Guid`):**

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

**In `css/style.css`, replace:**

```css
/* ===== BASE STYLES ===== */
body {
  font-family: var(--font-body);
  font-size: 1rem;
  background-color: var(--color-bg);
  color: var(--color-text);
}
```

**with:**

```css
/* ===== BASE & TYPOGRAPHY ===== */
body {
  font-family: var(--font-body);
  font-size: 1rem;
  background-color: var(--color-bg);
  color: var(--color-text);
}
```

**In `gallery.html`, add after line 6 (`<title>Gallery &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</`):**

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

**In `hills.html`, add after line 6 (`<title>Ski Hills &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide`):**

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

**In `index.html`, add after line 6 (`<title>Home &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</tit`):**

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

**In `lessons.html`, add after line 6 (`<title>Lessons &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</`):**

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&amp;family=Playfair+Display:wght@700&amp;display=swap" rel="stylesheet">
```

**Check:** Fonts load.

## Step 2 — Set the type scale

**Say:** h1 2.5rem, h2 1.8rem, h3 1.3rem. A scale keeps sizes consistent.

**Do:**

**In `css/style.css`, replace:**

```css
h1 {
  font-size: 2.25rem;
  text-align: center;
}

h2 {
  font-size: 1.6rem;
}
```

**with:**

```css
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

**Check:** Headings step down in size.

## Step 3 — Update the font stacks

**Say:** Web font, then a system fallback, then generic. If Google is blocked, the page still looks fine.

**Do:**

**In `css/style.css`, replace:**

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

**with:**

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
  --font-heading: 'Playfair Display', Georgia, serif;
  --font-body: 'Open Sans', Arial, Helvetica, sans-serif;
}
```

**Check:** Headings use Playfair and body uses Open Sans.

## Step 4 — Set line-height

**Say:** 1.6 for body and 1.25 for headings, unitless. WCAG 1.4.12 needs text to survive spacing changes.

**Do:**

**In `css/style.css`, replace:**

```css
/* ===== BASE & TYPOGRAPHY ===== */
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

**with:**

```css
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

**In `css/style.css`, delete:**

```css
p {
  line-height: 1.6;
}
```

**Check:** Text is easier to read.

## Step 5 — Add the container pattern

**Say:** max-width, margin 0 auto, and side padding. One class does the centering for all pages. Remove the old centering rule.

**Do:**

**In `conditions.html`, add after line 14 (`<header>`):**

```html
<div class="container">
```

**In `conditions.html`, add after line 23 (`</nav>`):**

```html
</div>
```

**In `conditions.html`, add after line 25 (`<main id="main">`):**

```html
<div class="container">
```

**In `conditions.html`, add after line 67 (`<p>Sample conditions shown. Check each hill&rsquo;s website for live s`):**

```html
</div>
```

**In `conditions.html`, add after line 69 (`<footer>`):**

```html
<div class="container">
```

**In `conditions.html`, add after line 72 (`<p><a href="#main">Back to top</a></p>`):**

```html
</div>
```

- Re-indent `conditions.html` (Format Document / Prettier).

**In `css/style.css`, delete:**

```css
/* ===== PAGE LAYOUT ===== */
#main {
  max-width: 900px;
  margin: 0 auto;
  padding: 0 1rem;
}
```

**In `css/style.css`, add at the end of the file:**

```css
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

**In `gallery.html`, add after line 14 (`<header>`):**

```html
<div class="container">
```

**In `gallery.html`, add after line 23 (`</nav>`):**

```html
</div>
```

**In `gallery.html`, add after line 25 (`<main id="main">`):**

```html
<div class="container">
```

**In `gallery.html`, add after line 41 (`</div>`):**

```html
</div>
```

**In `gallery.html`, add after line 43 (`<footer>`):**

```html
<div class="container">
```

**In `gallery.html`, add after line 46 (`<p><a href="#main">Back to top</a></p>`):**

```html
</div>
```

- Re-indent `gallery.html` (Format Document / Prettier).

**In `hills.html`, add after line 14 (`<header>`):**

```html
<div class="container">
```

**In `hills.html`, add after line 23 (`</nav>`):**

```html
</div>
```

**In `hills.html`, add after line 25 (`<main id="main">`):**

```html
<div class="container">
```

**In `hills.html`, add after line 56 (`</table>`):**

```html
</div>
```

**In `hills.html`, add after line 58 (`<footer>`):**

```html
<div class="container">
```

**In `hills.html`, add after line 61 (`<p><a href="#main">Back to top</a></p>`):**

```html
</div>
```

- Re-indent `hills.html` (Format Document / Prettier).

**In `index.html`, add after line 14 (`<header>`):**

```html
<div class="container">
```

**In `index.html`, add after line 23 (`</nav>`):**

```html
</div>
```

**In `index.html`, add after line 25 (`<main id="main">`):**

```html
<div class="container">
```

**In `index.html`, add after line 68 (`<p>Not sure where to start? <a href="hills.html#comparison">Compare ve`):**

```html
</div>
```

**In `index.html`, add after line 70 (`<footer>`):**

```html
<div class="container">
```

**In `index.html`, add after line 73 (`<p><a href="#main">Back to top</a></p>`):**

```html
</div>
```

- Re-indent `index.html` (Format Document / Prettier).

**In `lessons.html`, add after line 14 (`<header>`):**

```html
<div class="container">
```

**In `lessons.html`, add after line 23 (`</nav>`):**

```html
</div>
```

**In `lessons.html`, add after line 25 (`<main id="main">`):**

```html
<div class="container">
```

**In `lessons.html`, add after line 59 (`</form>`):**

```html
</div>
```

**In `lessons.html`, add after line 61 (`<footer>`):**

```html
<div class="container">
```

**In `lessons.html`, add after line 64 (`<p><a href="#main">Back to top</a></p>`):**

```html
</div>
```

- Re-indent `lessons.html` (Format Document / Prettier).

**Check:** Header, content, and footer line up.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 8.3 starts from this Final.
