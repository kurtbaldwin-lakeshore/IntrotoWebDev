# DT 1.1 — How the Web Works

**Goal:** Show that a browser just reads a text file: type a heading and a paragraph, save, reload.

**Work in:** `LP1/DT1_1_How_the_Web_Works/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** an empty index.html
**You should end with:** `LP1/DT1_1_How_the_Web_Works/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Open the empty index.html in the browser

**Say:** This is a web page. Right now it is an empty text file named index.html. The browser opens it and shows nothing, because there is nothing to show yet.

**Do:** No code yet. Open demonstrate/index.html in the browser: File > Open File, or drag it onto the tab.

**Check:** Browser tab shows a blank page.

## Step 2 — Add the heading

**Say:** Type one line of text between tags. The browser reads the tags and decides how to show the words inside. h1 means the top-level heading.

**Do:**

**In `index.html`, add at the end of the file:**

```html
<h1>Wisconsin Ski Hills &amp; Winter Trails Guide</h1>
```

**Check:** Heading shows in large bold text after you save and reload.

## Step 3 — Add the welcome paragraph

**Say:** Same idea with p for a paragraph. The text is the content; the tags tell the browser what kind of content it is.

**Do:**

**In `index.html`, add at the end of the file:**

```html
<p>Your guide to Wisconsin ski hills, Nordic trails, and winter fun.</p>
```

**Check:** Paragraph shows under the heading.

## Step 4 — Open DevTools and reload

**Say:** Open DevTools (F12), choose the Network tab, reload. The browser asked the folder for index.html. On a real site, that request goes to a server across the internet.

**Do:** No code. F12 > Network > reload the page.

**Check:** Network tab lists index.html with status 200.

## Step 5 — Change text, save, reload

**Say:** Edit a word, save, reload. This edit-save-reload loop is the rhythm for the whole course.

**Do:** No code. Change a word in the paragraph, Ctrl/Cmd+S, then F5 in the browser.

**Check:** The page shows the new word after reload.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 1.2 starts from this Final.
