# DT 7.2 — Class & ID Selectors, Specificity

**Goal:** Target single elements and learn hover and focus.

**Work in:** `LP7/DT7_2_Class_ID_Selectors_Specificity/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 7.1 Final (identical to this DT's starter)
**You should end with:** `LP7/DT7_2_Class_ID_Selectors_Specificity/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add class attributes in the HTML

**Say:** A class is a reusable name. Many elements can share one.

**Do:**

**In `gallery.html`, add after line 24 (`<p>A look at Wisconsin&rsquo;s slopes, trails, and lodges.</p>`):**

```html
<div class="gallery-grid">
```

**In `gallery.html`, add after line 36 (`</figure>`):**

```html
</div>
```

- Re-indent `gallery.html` (Format Document / Prettier).

**In `index.html`, replace:**

```html
<p>Season: <span>late November through March</span>.</p>
```

**with:**

```html
<p>Season: <span class="season">late November through March</span>.</p>
```

**Check:** No visual change yet.

## Step 2 — Style the classes

**Say:** A dot selects a class. Season turns accent color and the gallery gets a tinted background.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== CLASSES & IDS ===== */
.season {
  color: #C04020;
}

.gallery-grid {
  background-color: #EAF6F8;
}
```

**Check:** Season text and the gallery panel change.

## Step 3 — Style an ID

**Say:** A # selects an ID. It is unique and strong, so use it sparingly. Specificity: ID beats class beats element.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
#comparison {
  color: #0D7A8A;
}
```

**Check:** Heading color changes on Ski Hills.

## Step 4 — Add hover and focus together

**Say:** a:hover alone leaves keyboard users out. Always pair it with a:focus-visible in one rule (WCAG 2.4.7).

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== LINKS & FOCUS ===== */
a:hover,
a:focus-visible {
  color: #C04020;
  text-decoration: underline;
}
```

**Check:** Links change on hover and on Tab.

## Step 5 — Add a global focus outline

**Say:** * matches everything. One rule gives every focusable element a ring.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
*:focus-visible {
  outline: 3px solid #C04020;
  outline-offset: 2px;
}
```

**Check:** Tab shows a ring on every control.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 7.3 starts from this Final.
