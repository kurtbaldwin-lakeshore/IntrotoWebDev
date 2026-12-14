# DT 7.1 — From Inline to External Stylesheets

**Goal:** Move every inline style into one linked stylesheet.

**Work in:** `LP7/DT7_1_Style_Tag_Element_Selectors/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 6.4 Final (identical to this DT's starter)
**You should end with:** `LP7/DT7_1_Style_Tag_Element_Selectors/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Move the inline styles into a style block

**Say:** style goes in the head. h1 { } styles every h1. Delete the style attributes as you go. A selector picks the elements; the block lists the declarations.

**Do:**

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**with:**

```html
<figure>
```

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**with:**

```html
<figure>
```

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**with:**

```html
<figure>
```

**In `index.html`, add after line 6 (`<title>Home &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</tit`):**

```html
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

**In `index.html`, replace:**

```html
<body style="font-family: Arial, Helvetica, sans-serif; font-size: 1rem; background-color: #F7FBFC; color: #1E2D3D;">
```

**with:**

```html
<body>
```

**In `index.html`, replace:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem; font-family: Georgia, 'Times New Roman', serif; text-align: center;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
<p style="line-height: 1.6;">Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
<p style="line-height: 1.6;"><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
<p style="line-height: 1.6;">Season: <span style="font-weight: 700; font-style: italic;">late November through March</span>.</p>
```

**with:**

```html
<h1>Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
<p>Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
<p>Season: <span>late November through March</span>.</p>
```

**In `index.html`, replace:**

```html
<h2 style="font-family: Georgia, 'Times New Roman', serif; color: #0B3D54;">Featured Winter Highlights</h2>
<p style="line-height: 1.6;">Three Wisconsin hills stand out this season.</p>
```

**with:**

```html
<h2>Featured Winter Highlights</h2>
<p>Three Wisconsin hills stand out this season.</p>
```

**In `index.html`, replace:**

```html
<p style="line-height: 1.6;">Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

**with:**

```html
<p>Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

**In `index.html`, replace:**

```html
<h2 style="font-family: Georgia, 'Times New Roman', serif; color: #0B3D54;">Planning Order</h2>
<p style="line-height: 1.6;">Work through these steps before you head out.</p>
```

**with:**

```html
<h2>Planning Order</h2>
<p>Work through these steps before you head out.</p>
```

**In `index.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**with:**

```html
<figure>
```

**In `lessons.html`, replace:**

```html
<h1 style="color: #0B3D54;">Ski &amp; Snowboard Lesson Inquiry</h1>
```

**with:**

```html
<h1>Ski &amp; Snowboard Lesson Inquiry</h1>
```

**Check:** Page looks the same, with no inline styles left.

## Step 2 — Create css/style.css

**Say:** Create a css folder and a style.css file with the same rules. The block can now live in a file.

**Do:**

**Create `css/style.css`:**

```css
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

**Check:** The file exists with the rules.

## Step 3 — Link it and remove the style block

**Say:** link rel="stylesheet" goes in the head. Delete the style block. Page looks identical.

**Do:**

**In `index.html`, replace:**

```html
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

**with:**

```html
<link rel="stylesheet" href="css/style.css">
```

**Check:** Page looks the same, now from the file.

## Step 4 — Link it on every page

**Say:** Add the same link tag to the other four pages. They are instantly styled. This is the payoff.

**Do:**

**In `conditions.html`, add after line 6 (`<title>Conditions &mdash; Wisconsin Ski Hills &amp; Winter Trails Guid`):**

```html
<link rel="stylesheet" href="css/style.css">
```

**In `gallery.html`, add after line 6 (`<title>Gallery &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</`):**

```html
<link rel="stylesheet" href="css/style.css">
```

**In `hills.html`, add after line 6 (`<title>Ski Hills &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide`):**

```html
<link rel="stylesheet" href="css/style.css">
```

**In `lessons.html`, add after line 6 (`<title>Lessons &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</`):**

```html
<link rel="stylesheet" href="css/style.css">
```

**Check:** All five pages share the style.

## Step 5 — Add section comments to the CSS

**Say:** Comments make long stylesheets scannable.

**Do:**

**In `css/style.css`, replace:**

```css
body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1rem;
  background-color: #F7FBFC;
  color: #1E2D3D;
}
```

**with:**

```css
/* ===== BASE STYLES ===== */
body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 1rem;
  background-color: #F7FBFC;
  color: #1E2D3D;
}
```

**In `css/style.css`, replace:**

```css
figure {
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
}
```

**with:**

```css
/* ===== FIGURES ===== */
figure {
  border: 1px solid #CBD5E1;
  border-radius: 6px;
  padding: 1rem;
}
```

**Check:** Same look.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 7.2 starts from this Final.
