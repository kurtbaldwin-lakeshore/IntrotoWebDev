# DT 8.3 — Navigation, Backgrounds & Focus States

**Goal:** Style the navigation, skip link, hero, and positioned elements.

**Work in:** `LP8/DT8_3_Navigation_Backgrounds_Focus/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 8.2 Final (identical to this DT's starter)
**You should end with:** `LP8/DT8_3_Navigation_Backgrounds_Focus/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Style the nav links

**Say:** Remove underlines, set the color, and give links a hover and focus state that match.

**Do:**

**In `css/style.css`, replace:**

```css
nav a {
  display: block;
  padding: 0.5rem 0.9rem;
}
```

**with:**

```css
nav a {
  display: block;
  padding: 0.5rem 0.9rem;
  text-decoration: none;
  color: var(--color-primary);
  font-weight: 600;
  border-radius: 4px;
}

nav a:hover,
nav a:focus-visible {
  background-color: var(--color-primary);
  color: #FFFFFF;
}
```

**Check:** Nav looks like a menu.

## Step 2 — Style the current page

**Say:** [aria-current="page"] ties the HTML attribute from LP3 to a visible style.

**Do:**

**In `css/style.css`, add after the rule that starts `nav a:hover,`:**

```css
nav a[aria-current="page"] {
  border-bottom: 3px solid var(--color-accent);
}
```

**Check:** Current link has an underline bar.

## Step 3 — Show the skip link on focus

**Say:** top: -120px hides it off-screen. :focus-visible moves it back. Press Tab on a fresh page.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== ACCESSIBILITY ===== */
.skip-link {
  position: absolute;
  top: -120px;
  left: 0;
  background-color: var(--color-primary);
  color: #FFFFFF;
  padding: 0.75rem 1.25rem;
  text-decoration: none;
  font-weight: 700;
}

.skip-link:focus-visible {
  top: 0;
}
```

**Check:** Skip link appears on Tab.

## Step 4 — Style the header and footer

**Say:** Give them a surface color and a border.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== HEADER & FOOTER ===== */
header,
footer {
  background-color: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  padding: 0.75rem 0;
  color: var(--color-muted);
}

footer {
  border-top: 1px solid var(--color-border);
  border-bottom: none;
  margin-top: 2rem;
}
```

**Check:** Header and footer are separated.

## Step 5 — Add a hero with a background image

**Say:** A gradient on top of the image keeps white text readable. The overlay is what makes contrast pass.

**Do:**

**In `css/style.css`, add after the rule that starts `.skip-link:focus-visible {`:**

```css
/* ===== HERO ===== */
.hero {
  background-image: linear-gradient(rgba(11, 61, 84, 0.78), rgba(11, 61, 84, 0.78)), url("../images/granite-peak-slope.jpg");
  background-size: cover;
  background-position: center;
  color: #FFFFFF;
  padding: 2.5rem 1.5rem;
  border-radius: 6px;
  text-align: center;
}

.hero h1 {
  color: #FFFFFF;
}
```

**In `index.html`, add after line 29 (`<!-- ===== INTRO ===== -->`):**

```html
<section class="hero">
```

**In `index.html`, add after line 31 (`<p>Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</`):**

```html
</section>
```

- Re-indent `index.html` (Format Document / Prettier).

**Check:** Hero shows a dark photo with white text.

## Step 6 — Add sticky header and a badge

**Say:** sticky keeps the header visible. position: relative on the figure lets the absolute badge sit on top of it.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
header {
  position: sticky;
  top: 0;
  z-index: 10;
}

figure {
  position: relative;
}

.badge {
  position: absolute;
  top: 1.5rem;
  left: 1.5rem;
  background-color: var(--color-accent);
  color: #FFFFFF;
  font-weight: 700;
  font-size: 0.875rem;
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
}
```

**In `index.html`, add after line 67 (`<figure>`):**

```html
<span class="badge">Featured Hill</span>
```

**Check:** Header stays on scroll; badge floats.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 8.4 starts from this Final.
