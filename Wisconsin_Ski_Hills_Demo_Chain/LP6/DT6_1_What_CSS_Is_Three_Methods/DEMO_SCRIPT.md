# DT 6.1 — What CSS Is & The Three Methods

**Goal:** Style with the style attribute, the simplest way.

**Work in:** `LP6/DT6_1_What_CSS_Is_Three_Methods/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 5.3 Final (identical to this DT's starter)
**You should end with:** `LP6/DT6_1_What_CSS_Is_Three_Methods/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Color the main heading

**Say:** CSS is property: value; pairs. The style attribute goes in the opening tag. Semicolons end each declaration.

**Do:**

**In `index.html`, replace:**

```html
<h1>Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**with:**

```html
<h1 style="color: #0B3D54;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**Check:** Heading turns dark blue.

## Step 2 — Add a second declaration

**Say:** Separate declarations with semicolons. rem scales with the user's browser font size.

**Do:**

**In `index.html`, replace:**

```html
<h1 style="color: #0B3D54;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**with:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**Check:** Heading is larger.

## Step 3 — Style a heading on another page

**Say:** Inline styles only affect that one element. Open the Lessons page.

**Do:**

**In `lessons.html`, replace:**

```html
<h1>Ski &amp; Snowboard Lesson Inquiry</h1>
```

**with:**

```html
<h1 style="color: #0B3D54;">Ski &amp; Snowboard Lesson Inquiry</h1>
```

**Check:** Lessons heading is blue; other headings are not.

## Step 4 — Forget a semicolon

**Say:** Delete one semicolon. The second declaration silently fails. CSS does not show an error message.

**Do (demo only, not saved in Final):**

```
<h1 style="color: #0B3D54 font-size: 2.25rem;">...</h1>
```

**Check:** The second value stops working.

## Step 5 — Inspect in DevTools

**Say:** Right-click, Inspect, and show the Styles panel. The browser lists the inline style.

**Do:** No code. Right-click the heading > Inspect.

**Check:** Inline style shows in the Styles panel.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 6.2 starts from this Final.
