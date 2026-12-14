# DT 1.3 — Your First HTML Document

**Goal:** Wrap the content in a real HTML document: doctype, html, head, title, body.

**Work in:** `LP1/DT1_3_Your_First_HTML_Document/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 1.2 Final (identical to this DT's starter)
**You should end with:** `LP1/DT1_3_Your_First_HTML_Document/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the doctype and the html element

**Say:** The doctype tells the browser this is modern HTML. The lang attribute tells screen readers which language to speak: that is WCAG 3.1.1.

**Do:**

**In `index.html`, add at the top of the file:**

```html
<!DOCTYPE html>
<html lang="en">
```

**In `index.html`, add at the end of the file:**

```html
</html>
```

**Check:** Page still shows the same content.

## Step 2 — Add the head

**Say:** The head is information about the page, not content. charset makes accented characters work, viewport makes it behave on phones, and title is the text on the browser tab.

**Do:**

**In `index.html`, add after line 2 (`<html lang="en">`):**

```html
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Wisconsin Ski Hills &amp; Winter Trails Guide</title>
</head>
```

**Check:** Browser tab shows the title.

## Step 3 — Wrap the content in body

**Say:** Everything people see goes inside body. Now the page is a complete document.

**Do:**

**In `index.html`, add after line 7 (`</head>`):**

```html
<body>
```

**In `index.html`, add after line 10 (`<p>Granite Peak in Wausau offers a 700-foot vertical drop with runs fo`):**

```html
</body>
```

- Re-indent `index.html` (Format Document / Prettier).

**Check:** Page looks the same; the tags are now correct. Validate it at validator.w3.org to show zero errors.

## Step 4 — Reload and read the tab title

**Say:** Point at the tab. That text also appears in search results and is the first thing a screen reader announces.

**Do:** No code. Reload and point to the tab title.

**Check:** Tab shows "Wisconsin Ski Hills & Winter Trails Guide".

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 1.4 starts from this Final.
