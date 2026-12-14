# DT 2.2 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the images folder

## Step 2 — Add the featured figure

`index.html`

```
<!-- ===== FEATURED SLOPE ===== -->
<figure>
  <img src="images/granite-peak-slope.jpg" alt="Groomed ski run lined with snowy evergreens below a mountain ridge" width="800" height="420">
  <figcaption>Featured slope view &mdash; Granite Peak in Wausau, WI.</figcaption>
</figure>
```

## Step 3 — Compare good and bad alt text

`(demo)`

```
<!-- Weak -->
<img src="images/granite-peak-slope.jpg" alt="image">

<!-- Better -->
<img src="images/granite-peak-slope.jpg" alt="Groomed ski run lined with snowy evergreens below a mountain ridge" width="800" height="420">
```

## Step 4 — Add gallery figures

`index.html`

```
<!-- ===== GALLERY ===== -->
<h2>Photo Gallery</h2>
<figure>
  <img src="images/nordic-trail.jpg" alt="Groomed cross-country ski tracks through pine woods" width="800" height="420">
  <figcaption>Groomed cross-country Nordic trails</figcaption>
</figure>
<figure>
  <img src="images/ski-lodge.jpg" alt="Timber lodge with a deep snow-covered roof and lantern-lit porch at dusk" width="800" height="420">
  <figcaption>Base lodge &amp; warm-up area</figcaption>
</figure>
```

## Step 5 — Show a decorative image

`(demo)`

```
<img src="images/divider.svg" alt="" width="800" height="40">
```
