# DT 4.1 — Semantic HTML5

**Goal:** Replace generic div wrappers with landmark elements.

**Work in:** `LP4/DT4_1_Semantic_HTML5/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 3.3 Final (identical to this DT's starter)
**You should end with:** `LP4/DT4_1_Semantic_HTML5/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Change the header div to header

**Say:** Same job, but now the browser and screen readers know it is the page header.

**Do:**

**In `conditions.html`, replace:**

```html
<div class="site-header">
```

**with:**

```html
<header>
```

**In `conditions.html`, replace:**

```html
</div>
```

**with:**

```html
</header>
```

**In `gallery.html`, replace:**

```html
<div class="site-header">
```

**with:**

```html
<header>
```

**In `gallery.html`, replace:**

```html
</div>
```

**with:**

```html
</header>
```

**In `hills.html`, replace:**

```html
<div class="site-header">
```

**with:**

```html
<header>
```

**In `hills.html`, replace:**

```html
</div>
```

**with:**

```html
</header>
```

**In `index.html`, replace:**

```html
<div class="site-header">
```

**with:**

```html
<header>
```

**In `index.html`, replace:**

```html
</div>
```

**with:**

```html
</header>
```

**In `lessons.html`, replace:**

```html
<div class="site-header">
```

**with:**

```html
<header>
```

**In `lessons.html`, replace:**

```html
</div>
```

**with:**

```html
</header>
```

**Check:** No visual change.

## Step 2 — Change the content wrapper to main

**Say:** main appears once per page. The skip link target stays id="main".

**Do:**

**In `conditions.html`, replace:**

```html
<div id="main">
```

**with:**

```html
<main id="main">
```

**In `conditions.html`, replace:**

```html
</div>
```

**with:**

```html
</main>
```

**In `gallery.html`, replace:**

```html
<div id="main">
```

**with:**

```html
<main id="main">
```

**In `gallery.html`, replace:**

```html
</div>
```

**with:**

```html
</main>
```

**In `hills.html`, replace:**

```html
<div id="main">
```

**with:**

```html
<main id="main">
```

**In `hills.html`, replace:**

```html
</div>
```

**with:**

```html
</main>
```

**In `index.html`, replace:**

```html
<div id="main">
```

**with:**

```html
<main id="main">
```

**In `index.html`, replace:**

```html
</div>
```

**with:**

```html
</main>
```

**In `lessons.html`, replace:**

```html
<div id="main">
```

**with:**

```html
<main id="main">
```

**In `lessons.html`, replace:**

```html
</div>
```

**with:**

```html
</main>
```

**Check:** No visual change; skip link still works.

## Step 3 — Change the footer div to footer

**Say:** The last landmark. Page structure now has header, main, and footer.

**Do:**

**In `conditions.html`, replace:**

```html
<div class="site-footer">
```

**with:**

```html
<footer>
```

**In `conditions.html`, replace:**

```html
</div>
```

**with:**

```html
</footer>
```

**In `gallery.html`, replace:**

```html
<div class="site-footer">
```

**with:**

```html
<footer>
```

**In `gallery.html`, replace:**

```html
</div>
```

**with:**

```html
</footer>
```

**In `hills.html`, replace:**

```html
<div class="site-footer">
```

**with:**

```html
<footer>
```

**In `hills.html`, replace:**

```html
</div>
```

**with:**

```html
</footer>
```

**In `index.html`, replace:**

```html
<div class="site-footer">
```

**with:**

```html
<footer>
```

**In `index.html`, replace:**

```html
</div>
```

**with:**

```html
</footer>
```

**In `lessons.html`, replace:**

```html
<div class="site-footer">
```

**with:**

```html
<footer>
```

**In `lessons.html`, replace:**

```html
</div>
```

**with:**

```html
</footer>
```

**Check:** No visual change.

## Step 4 — Wrap content groups in section

**Say:** Each section has its own heading. Use section for a themed group, not just for styling.

**Do:**

**In `index.html`, add after line 28 (`<div class="planner">`):**

```html
<section>
```

**In `index.html`, add after line 43 (`<p>Groomed Nordic trails wind through pine forests near every featured`):**

```html
</section>
<section>
```

**In `index.html`, add after line 51 (`</ol>`):**

```html
</section>
```

- Re-indent `index.html` (Format Document / Prettier).

**Check:** No visual change.

## Step 5 — Open the Accessibility tree

**Say:** DevTools > Elements > Accessibility. Show the landmarks. A screen reader user can jump between them.

**Do:** No code. DevTools > Elements > Accessibility tab.

**Check:** Banner, navigation, main, and contentinfo regions appear.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 4.2 starts from this Final.
