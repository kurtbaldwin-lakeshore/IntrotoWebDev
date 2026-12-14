# DT 1.2 — Your Code Editor (VS Code)

**Goal:** Show the editor features that make writing HTML easier: Live Server, formatting, saving.

**Work in:** `LP1/DT1_2_Code_Editor_VS_Code/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 1.1 Final (identical to this DT's starter)
**You should end with:** `LP1/DT1_2_Code_Editor_VS_Code/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Open the folder in VS Code and start Live Server

**Say:** Open the whole folder, not one file. Right-click index.html and choose Open with Live Server. The browser refreshes itself every time you save.

**Do:** No code. VS Code > File > Open Folder > demonstrate, then right-click index.html > Open with Live Server.

**Check:** Browser opens at an address like 127.0.0.1:5500.

## Step 2 — Add a second paragraph

**Say:** Add a second p about Granite Peak. Notice VS Code helps you type: it suggests tags and closes them for you.

**Do:**

**In `index.html`, add at the end of the file:**

```html
<p>Granite Peak in Wausau offers a 700-foot vertical drop with runs for beginners through experts.</p>
```

**Check:** Both paragraphs show in the browser without pressing refresh.

## Step 3 — Format with Prettier

**Say:** Format the file (Shift+Alt+F, or Shift+Option+F on Mac). Prettier fixes the indentation so you can see which tags are inside which. Clean indentation also makes mistakes easy to spot.

**Do:** No code change here. Run Format Document in VS Code.

**Check:** Lines are evenly indented.

## Step 4 — Watch the browser update by itself

**Say:** Change a word and save. The browser updates without you touching it.

**Do:** No code. Change one word, press Ctrl/Cmd+S, and watch the browser.

**Check:** Page updates on save.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 1.3 starts from this Final.
