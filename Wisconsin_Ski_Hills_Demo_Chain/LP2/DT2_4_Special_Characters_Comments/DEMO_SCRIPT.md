# DT 2.4 — Special Characters, div, span & Comments

**Goal:** Use entities, grouping elements, and comments.

**Work in:** `LP2/DT2_4_Special_Characters_Comments/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 2.3 Final (identical to this DT's starter)
**You should end with:** `LP2/DT2_4_Special_Characters_Comments/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add a footer with entities

**Say:** &amp; shows an ampersand, &copy; shows the copyright symbol, &mdash; shows a dash. Type a plain & and the validator complains.

**Do:**

**In `index.html`, add after line 80 (`</table>`):**

```html
<div class="site-footer">
  <p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>
</div>
```

**Check:** The footer shows the copyright line.

## Step 2 — Show less-than and greater-than signs

**Say:** Type &lt; and &gt; to show these signs in text. A raw < tells the browser a tag is starting, so it would swallow your text. The same entities let you write about tags, like &lt;h1&gt;.

**Do:**

**In `index.html`, replace:**

```html
<p>Groomed Nordic trails wind through pine forests near every featured hill.</p>
```

**with:**

```html
<p>Groomed Nordic trails wind through pine forests near every featured hill. Loops under 3 miles (&lt; 3 mi) suit beginners; loops over 8 miles (&gt; 8 mi) are for experienced skiers.</p>
```

**Check:** The Winter Trails paragraph shows "< 3 mi" and "> 8 mi".

## Step 3 — Group content with a div

**Say:** div has no meaning. It is a grouping box. Use it when you need to group things and no better element exists.

**Do:**

**In `index.html`, add after line 13 (`<p>Trail Desk<br>Wausau, Wisconsin</p>`):**

```html
<div class="planner">
```

**In `index.html`, add after line 36 (`</ol>`):**

```html
</div>
```

- Re-indent `index.html` (Format Document / Prettier).

**Check:** Nothing changes visually.

## Step 4 — Mark a phrase with a span

**Say:** span groups a phrase inside a line. It does nothing until CSS styles it. That is why we add it now.

**Do:**

**In `index.html`, add after line 12 (`<p><strong>Granite Peak</strong> in Wausau offers a <em>700-foot verti`):**

```html
<p>Season: <span>late November through March</span>.</p>
```

**Check:** Page text is unchanged.

## Step 5 — Add a TODO comment

**Say:** A TODO comment reminds you of unfinished work. Remove it when the work is done.

**Do:**

**In `index.html`, add after line 14 (`<p>Trail Desk<br>Wausau, Wisconsin</p>`):**

```html
<!-- TODO: link to a live snow report -->
```

**Check:** Comment does not show.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 3.1 starts from this Final.
