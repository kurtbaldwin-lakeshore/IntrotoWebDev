# DT 6.3 — Color, Backgrounds & Borders (Inline)

**Goal:** Color, box, and contrast with inline styles.

**Work in:** `LP6/DT6_3_Color_Background_Border_Inline/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 6.2 Final (identical to this DT's starter)
**You should end with:** `LP6/DT6_3_Color_Background_Border_Inline/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Set page colors on body

**Say:** background-color fills the box. Set text color at the same time so they work as a pair.

**Do:**

**In `index.html`, replace:**

```html
<body style="font-family: Arial, Helvetica, sans-serif; font-size: 1rem;">
```

**with:**

```html
<body style="font-family: Arial, Helvetica, sans-serif; font-size: 1rem; background-color: #F7FBFC; color: #1E2D3D;">
```

**Check:** Soft background with dark text.

## Step 2 — Add a border to the figure

**Say:** Border shorthand is width, style, color. All three are needed.

**Do:**

**In `gallery.html`, replace:**

```html
<figure>
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**In `gallery.html`, replace:**

```html
<figure>
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**In `gallery.html`, replace:**

```html
<figure>
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**In `index.html`, replace:**

```html
<figure>
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**Check:** A border around the picture.

## Step 3 — Round the corners and add padding

**Say:** border-radius rounds the corners. padding is space between the content and the border.

**Do:**

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**In `gallery.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**In `index.html`, replace:**

```html
<figure style="border: 1px solid #CBD5E1;">
```

**with:**

```html
<figure style="border: 1px solid #CBD5E1; border-radius: 6px; padding: 1rem;">
```

**Check:** Rounded card.

## Step 4 — Check the contrast

**Say:** Open the WebAIM Contrast Checker. Normal text needs 4.5:1 (WCAG 1.4.3).

**Do:** No code. webaim.org/resources/contrastchecker with #1E2D3D on #F7FBFC.

**Check:** Primary text on background passes.

## Step 5 — Check nothing else broke

**Say:** Click through the pages. Lists, images, and the form should be unchanged.

**Do:** No code. Click through every page.

**Check:** All pages render.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 6.4 starts from this Final.
