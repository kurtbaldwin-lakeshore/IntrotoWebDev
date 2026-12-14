# DT 1.4 — Headings, Text Elements & Comments

**Goal:** Structure the page with headings and meaningful text elements.

**Work in:** `LP1/DT1_4_Text_Elements/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 1.3 Final (identical to this DT's starter)
**You should end with:** `LP1/DT1_4_Text_Elements/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add two h2 section headings

**Say:** One h1 per page, then h2 for sections. Headings are an outline: screen reader users jump between them.

**Do:**

**In `index.html`, add after line 11 (`<p>Granite Peak in Wausau offers a 700-foot vertical drop with runs fo`):**

```html
<h2>Featured Winter Highlights</h2>
<p>Three Wisconsin hills stand out this season.</p>
<h2>Planning Order</h2>
<p>Work through these steps before you head out.</p>
```

**Check:** Two new headings under the introduction.

## Step 2 — Add an h3 under the highlights

**Say:** h3 is a subsection of the h2 above it. Never skip a level, for example h1 straight to h3.

**Do:**

**In `index.html`, add after line 13 (`<p>Three Wisconsin hills stand out this season.</p>`):**

```html
<h3>Winter Trails</h3>
<p>Groomed Nordic trails wind through pine forests near every featured hill.</p>
```

**Check:** h3 shows smaller than the h2.

## Step 3 — Add strong and em

**Say:** strong means important, em means emphasis. They also change how a screen reader says the words, which a plain bold or italic style would not.

**Do:**

**In `index.html`, replace:**

```html
<p>Granite Peak in Wausau offers a 700-foot vertical drop with runs for beginners through experts.</p>
```

**with:**

```html
<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot vertical drop</em> with runs for beginners through experts.</p>
```

**Check:** Granite Peak is bold and the vertical drop is italic.

## Step 4 — Add a short note with a br

**Say:** br is a line break inside a paragraph. Use it where the break belongs, like a two-line address, and not for spacing.

**Do:**

**In `index.html`, add after line 11 (`<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot verti`):**

```html
<p>Trail Desk<br>Wausau, Wisconsin</p>
```

**Check:** Two short lines inside one paragraph.

## Step 5 — Add section comments

**Say:** Comments are notes to yourself and other developers. The browser ignores them. They make a long file easy to scan.

**Do:**

**In `index.html`, add after line 8 (`<body>`):**

```html
<!-- ===== INTRO ===== -->
```

**In `index.html`, add after line 12 (`<p>Trail Desk<br>Wausau, Wisconsin</p>`):**

```html
<!-- ===== HIGHLIGHTS ===== -->
```

**In `index.html`, add after line 16 (`<p>Groomed Nordic trails wind through pine forests near every featured`):**

```html
<!-- ===== PLANNING ===== -->
```

**Check:** Comments do not show in the browser.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 2.1 starts from this Final.
