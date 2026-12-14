# DT 2.3 — HTML Tables

**Goal:** Build an accessible comparison table.

**Work in:** `LP2/DT2_3_HTML_Tables/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 2.2 Final (identical to this DT's starter)
**You should end with:** `LP2/DT2_3_HTML_Tables/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the table and caption

**Say:** Tables are for data in rows and columns, not for layout. caption names the table for everyone, including screen readers.

**Do:**

**In `index.html`, add after line 51 (`</figure>`):**

```html
<!-- ===== COMPARISON TABLE ===== -->
<h2>Compare the Hills</h2>
<table>
  <caption>Wisconsin Ski Hill Comparison</caption>
</table>
```

**Check:** A heading and an empty table.

## Step 2 — Add the header row

**Say:** thead holds the header row. th with scope="col" tells assistive technology these cells label the columns.

**Do:**

**In `index.html`, add after line 55 (`<caption>Wisconsin Ski Hill Comparison</caption>`):**

```html
<thead>
  <tr>
    <th scope="col">Ski Hill</th>
    <th scope="col">Town</th>
    <th scope="col">Vertical Drop</th>
  </tr>
</thead>
```

**Check:** Column headings show.

## Step 3 — Add the body rows

**Say:** tbody holds the data. Each tr is a row and each td is a cell.

**Do:**

**In `index.html`, add after line 62 (`</thead>`):**

```html
<tbody>
  <tr>
    <td>Granite Peak</td>
    <td>Wausau</td>
    <td>700 ft</td>
  </tr>
  <tr>
    <td>Cascade Mountain</td>
    <td>Portage</td>
    <td>460 ft</td>
  </tr>
  <tr>
    <td>Tyrol Basin</td>
    <td>Mount Horeb</td>
    <td>300 ft</td>
  </tr>
</tbody>
```

**Check:** Three rows of data.

## Step 4 — Make the first cell of each row a row header

**Say:** Use th scope="row" for the ski hill name. Now a screen reader can say "Granite Peak, Town, Wausau."

**Do:**

**In `index.html`, replace:**

```html
<td>Granite Peak</td>
```

**with:**

```html
<th scope="row">Granite Peak</th>
```

**In `index.html`, replace:**

```html
<td>Cascade Mountain</td>
```

**with:**

```html
<th scope="row">Cascade Mountain</th>
```

**In `index.html`, replace:**

```html
<td>Tyrol Basin</td>
```

**with:**

```html
<th scope="row">Tyrol Basin</th>
```

**Check:** Hill names show in bold.

## Step 5 — Refresh and review

**Say:** Point out that the structure comes from the tags, not from the look. We make it look good in the CSS weeks.

**Do:** No code. Refresh and show the table.

**Check:** Table renders as a plain grid.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 2.4 starts from this Final.
