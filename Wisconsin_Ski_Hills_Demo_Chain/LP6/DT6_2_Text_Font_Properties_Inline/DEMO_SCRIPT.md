# DT 6.2 — Text & Font Properties (Inline)

**Goal:** Set fonts, line height, weight, and alignment with inline styles.

**Work in:** `LP6/DT6_2_Text_Font_Properties_Inline/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 6.1 Final (identical to this DT's starter)
**You should end with:** `LP6/DT6_2_Text_Font_Properties_Inline/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Set font family and size

**Say:** A font stack lists fallbacks ending in a generic family. Size in rem, not px, so it respects the user's browser setting (WCAG 1.4.4).

**Do:**

**In `index.html`, replace:**

```html
<body>
```

**with:**

```html
<body style="font-family: Arial, Helvetica, sans-serif; font-size: 1rem;">
```

**In `index.html`, replace:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**with:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem; font-family: Georgia, 'Times New Roman', serif;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**In `index.html`, replace:**

```html
<h2>Featured Winter Highlights</h2>
```

**with:**

```html
<h2 style="font-family: Georgia, 'Times New Roman', serif; color: #0B3D54;">Featured Winter Highlights</h2>
```

**In `index.html`, replace:**

```html
<h2>Planning Order</h2>
```

**with:**

```html
<h2 style="font-family: Georgia, 'Times New Roman', serif; color: #0B3D54;">Planning Order</h2>
```

**Check:** Text changes to the new fonts.

## Step 2 — Add line-height to paragraphs

**Say:** Unitless 1.6 scales with the font size. Tight lines are hard to read.

**Do:**

**In `index.html`, replace:**

```html
<p>Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
<p>Season: <span>late November through March</span>.</p>
```

**with:**

```html
<p style="line-height: 1.6;">Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
<p style="line-height: 1.6;"><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
<p style="line-height: 1.6;">Season: <span>late November through March</span>.</p>
```

**In `index.html`, replace:**

```html
<p>Three Wisconsin hills stand out this season.</p>
```

**with:**

```html
<p style="line-height: 1.6;">Three Wisconsin hills stand out this season.</p>
```

**In `index.html`, replace:**

```html
<p>Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

**with:**

```html
<p style="line-height: 1.6;">Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

**In `index.html`, replace:**

```html
<p>Work through these steps before you head out.</p>
```

**with:**

```html
<p style="line-height: 1.6;">Work through these steps before you head out.</p>
```

**Check:** Paragraphs have more breathing room.

## Step 3 — Set weight and style on a span

**Say:** font-weight and font-style change how the text looks. The span we added earlier now has a purpose.

**Do:**

**In `index.html`, replace:**

```html
<p style="line-height: 1.6;">Season: <span>late November through March</span>.</p>
```

**with:**

```html
<p style="line-height: 1.6;">Season: <span style="font-weight: 700; font-style: italic;">late November through March</span>.</p>
```

**Check:** Season dates are bold italic.

## Step 4 — Center the heading

**Say:** text-align works on block elements like headings and paragraphs.

**Do:**

**In `index.html`, replace:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem; font-family: Georgia, 'Times New Roman', serif;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**with:**

```html
<h1 style="color: #0B3D54; font-size: 2.25rem; font-family: Georgia, 'Times New Roman', serif; text-align: center;">Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**Check:** Heading is centered.

## Step 5 — Count the style attributes

**Say:** Count how many times you typed styles. Imagine 50 pages. That is the problem the next lessons solve.

**Do:** No code. Scroll through index.html and count style=.

**Check:** You typed a lot of style attributes.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 6.3 starts from this Final.
