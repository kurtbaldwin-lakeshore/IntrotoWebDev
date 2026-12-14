# DT 2.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the table and caption

`index.html`

```
<!-- ===== COMPARISON TABLE ===== -->
<h2>Compare the Hills</h2>
<table>
  <caption>Wisconsin Ski Hill Comparison</caption>
</table>
```

## Step 2 — Add the header row

`index.html`

```
<thead>
  <tr>
    <th scope="col">Ski Hill</th>
    <th scope="col">Town</th>
    <th scope="col">Vertical Drop</th>
  </tr>
</thead>
```

## Step 3 — Add the body rows

`index.html`

```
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

## Step 4 — Make the first cell of each row a row header

`index.html`

```
<th scope="row">Granite Peak</th>
```

`index.html`

```
<th scope="row">Cascade Mountain</th>
```

`index.html`

```
<th scope="row">Tyrol Basin</th>
```
