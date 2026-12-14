# DT 6.4 — The Limits of Inline CSS

**Goal:** Feel the pain of inline CSS. The code does not change; the next lesson fixes it.

**Work in:** `LP6/DT6_4_Inline_CSS_Limitations/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 6.3 Final (identical to this DT's starter)
**You should end with:** `LP6/DT6_4_Inline_CSS_Limitations/final` (the same files as starter: this lesson changes no code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Count the repetition

**Say:** Count how many attributes carry the same styles. Change one color and you must find every copy.

**Do:** No code. Scroll through index.html and count style=.

**Check:** A long list of repeated styles.

## Step 2 — Try :hover inline

**Say:** There is no way to write :hover inside the style attribute. Hover and focus states need a stylesheet.

**Do (demo only, not saved in Final):**

```
<a href="hills.html" style=":hover { color: red; }">Ski hills</a>  <!-- does not work -->
```

**Check:** Nothing happens.

## Step 3 — Open another page

**Say:** The Hills page has no styles, because each page needs its own attributes. We repeat everything per page.

**Do:** No code. Open hills.html.

**Check:** Hills page is unstyled.

## Step 4 — Show specificity

**Say:** Inline styles always win, which makes later stylesheet rules hard to apply. That is why we remove them next.

**Do:** No code. Show a stylesheet rule that gets overridden by an inline style.

**Check:** Inline style overrides.

## Step 5 — Preview the next lesson

**Say:** Next time: delete every inline style and move the rules into one stylesheet. One file, every page.

**Do:** No code. Show the stylesheet link tag on the board.

**Check:** Students see the goal.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 7.1 starts from this Final.
