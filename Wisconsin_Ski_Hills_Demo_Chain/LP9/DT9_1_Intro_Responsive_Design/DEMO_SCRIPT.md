# DT 9.1 — Introduction to Responsive Design

**Goal:** Make the site work on a phone.

**Work in:** `LP9/DT9_1_Intro_Responsive_Design/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 8.5 Final (identical to this DT's starter)
**You should end with:** `LP9/DT9_1_Intro_Responsive_Design/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Confirm the viewport tag

**Say:** This tag has been there since LP1. Remove it, reload on a phone view, and watch everything shrink. Put it back.

**Do (demo only, not saved in Final):**

```
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

**Check:** Page stays readable at 375px.

## Step 2 — Keep images inside their boxes

**Say:** max-width: 100% stops an image from being wider than its container.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== RESPONSIVE ===== */
img {
  max-width: 100%;
  height: auto;
  display: block;
}
```

**Check:** No sideways scroll from images.

## Step 3 — Wrap the table

**Say:** A wrapper with overflow-x: auto lets the table scroll by itself.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
.table-wrapper {
  overflow-x: auto;
}
```

**In `hills.html`, add after line 32 (`<h2 id="comparison">Compare the Hills</h2>`):**

```html
<div class="table-wrapper">
```

**In `hills.html`, add after line 60 (`</div>`):**

```html
</div>
```

- Re-indent `hills.html` (Format Document / Prettier).

**Check:** Table scrolls inside its box.

## Step 4 — Stack the gallery on small screens

**Say:** Start with a column, then widen. Stacked is the mobile default.

**Do:**

**In `css/style.css`, replace:**

```css
/* ===== GALLERY LAYOUT ===== */
.gallery-grid {
  display: flex;
  gap: 1.5rem;
}
```

**with:**

```css
/* ===== GALLERY LAYOUT ===== */
.gallery-grid {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
```

**Check:** Pictures stack on a phone.

## Step 5 — Add a media query

**Say:** @media (min-width: 768px) applies only on wider screens.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
@media (min-width: 768px) {
  h1 {
    font-size: 2.75rem;
  }

  .gallery-grid {
    flex-direction: row;
  }
}
```

**Check:** Gallery is a row on a laptop and a column on a phone.

## Step 6 — Test at 375px and 768px

**Say:** DevTools Device Toolbar. No horizontal scrollbar on the page.

**Do:** No code. DevTools > Device Toolbar.

**Check:** Layout adapts.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 9.2 starts from this Final.
