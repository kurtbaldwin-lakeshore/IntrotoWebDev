# DT 3.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add a fragment link

`hills.html`

```
<h2 id="comparison">Compare the Hills</h2>
```

`index.html`

```
<p>Not sure where to start? <a href="hills.html#comparison">Compare vertical drops side by side</a>.</p>
```

## Step 2 — Add a back-to-top link

`conditions.html`

```
<p><a href="#main">Back to top</a></p>
```

`gallery.html`

```
<p><a href="#main">Back to top</a></p>
```

`hills.html`

```
<p><a href="#main">Back to top</a></p>
```

`index.html`

```
<p><a href="#main">Back to top</a></p>
```

`lessons.html`

```
<p><a href="#main">Back to top</a></p>
```

## Step 3 — Break a link on purpose

`(demo)`

```
<!-- Broken on purpose -->
<a href="hill.html">Ski hill directory</a>
```
