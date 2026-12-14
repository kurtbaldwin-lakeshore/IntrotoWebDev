# DT 3.3 — Fragment Links & Link Checks

**Goal:** Link to a spot inside a page and check for broken links.

**Work in:** `LP3/DT3_3_Fragment_Links_Link_Checks/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 3.2 Final (identical to this DT's starter)
**You should end with:** `LP3/DT3_3_Fragment_Links_Link_Checks/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add a fragment link

**Say:** Give a heading an id and link to it with #id. Across pages, put the page first: hills.html#comparison. We also clear the TODO from earlier.

**Do:**

**In `hills.html`, replace:**

```html
<h2>Compare the Hills</h2>
```

**with:**

```html
<h2 id="comparison">Compare the Hills</h2>
```

**In `index.html`, delete:**

```html
<!-- TODO: link to a live snow report -->
```

**In `index.html`, add after line 60 (`<p>Planning a trip? Read the <a href="https://www.travelwisconsin.com/`):**

```html
<p>Not sure where to start? <a href="hills.html#comparison">Compare vertical drops side by side</a>.</p>
```

**Check:** The link jumps straight to the comparison table.

## Step 2 — Add a back-to-top link

**Say:** Another fragment link. The skip link you built is also a fragment link.

**Do:**

**In `conditions.html`, add after line 67 (`<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>`):**

```html
<p><a href="#main">Back to top</a></p>
```

**In `gallery.html`, add after line 39 (`<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>`):**

```html
<p><a href="#main">Back to top</a></p>
```

**In `hills.html`, add after line 56 (`<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>`):**

```html
<p><a href="#main">Back to top</a></p>
```

**In `index.html`, add after line 64 (`<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>`):**

```html
<p><a href="#main">Back to top</a></p>
```

**In `lessons.html`, add after line 27 (`<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>`):**

```html
<p><a href="#main">Back to top</a></p>
```

**Check:** The link scrolls up.

## Step 3 — Break a link on purpose

**Say:** Change a file name. DevTools Network shows a red 404. Fixing broken links is part of every launch checklist.

**Do (demo only, not saved in Final):**

```
<!-- Broken on purpose -->
<a href="hill.html">Ski hill directory</a>
```

**Check:** DevTools shows a 404.

## Step 4 — Fix it and Tab through

**Say:** Restore the correct name. Put the mouse away and Tab through the page. Every link should be reachable, with a visible focus.

**Do:** No code. Restore the file name and Tab through the page.

**Check:** Every link receives focus.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 4.1 starts from this Final.
