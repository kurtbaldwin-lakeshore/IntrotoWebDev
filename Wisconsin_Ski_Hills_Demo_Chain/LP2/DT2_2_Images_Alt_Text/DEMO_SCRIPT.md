# DT 2.2 — Images & Alt Text

**Goal:** Add images with useful alt text and captions.

**Work in:** `LP2/DT2_2_Images_Alt_Text/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 2.1 Final (identical to this DT's starter)
**You should end with:** `LP2/DT2_2_Images_Alt_Text/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the images folder

**Say:** Keep images in their own folder. Paths in HTML are relative to the page, so images/name.svg means "the images folder next to this file." Drag the folder into VS Code.

**Do:**

- Copy `images/granite-peak-slope.jpg` into the project.

- Copy `images/nordic-trail.jpg` into the project.

- Copy `images/ski-lodge.jpg` into the project.

**Check:** The images folder sits next to index.html.

## Step 2 — Add the featured figure

**Say:** img needs src and alt. Width and height let the browser reserve space before the image loads. figure groups the picture with its figcaption.

**Do:**

**In `index.html`, add after line 36 (`</ol>`):**

```html
<!-- ===== FEATURED SLOPE ===== -->
<figure>
  <img src="images/granite-peak-slope.jpg" alt="Groomed ski run lined with snowy evergreens below a mountain ridge" width="800" height="420">
  <figcaption>Featured slope view &mdash; Granite Peak in Wausau, WI.</figcaption>
</figure>
```

**Check:** The ski hill picture and caption show.

## Step 3 — Compare good and bad alt text

**Say:** Alt text describes what the image does or shows. "image1" or "picture" tells a screen reader user nothing. A missing alt is a validation error and a WCAG 1.1.1 failure.

**Do (demo only, not saved in Final):**

```
<!-- Weak -->
<img src="images/granite-peak-slope.jpg" alt="image">

<!-- Better -->
<img src="images/granite-peak-slope.jpg" alt="Groomed ski run lined with snowy evergreens below a mountain ridge" width="800" height="420">
```

**Check:** Show the alt text in DevTools.

## Step 4 — Add gallery figures

**Say:** Two more figures. This section grows long, and later we move it to its own page.

**Do:**

**In `index.html`, add after line 41 (`</figure>`):**

```html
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

**Check:** Two more pictures and captions.

## Step 5 — Show a decorative image

**Say:** If an image is only decoration, use alt="" so screen readers skip it. This is different from leaving alt off.

**Do (demo only, not saved in Final):**

```
<img src="images/divider.svg" alt="" width="800" height="40">
```

**Check:** No visible change.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 2.3 starts from this Final.
