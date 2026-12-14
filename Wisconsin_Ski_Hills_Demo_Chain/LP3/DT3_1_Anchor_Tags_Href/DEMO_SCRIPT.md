# DT 3.1 — Anchor Tags & href

**Goal:** Split the long page into pages, then connect them with links.

**Work in:** `LP3/DT3_1_Anchor_Tags_Href/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 2.4 Final (identical to this DT's starter)
**You should end with:** `LP3/DT3_1_Anchor_Tags_Href/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Split the long page into five pages

**Say:** The page got long, so we split it. Copy the page shell into hills, gallery, conditions, and lessons, then move the table to hills and the gallery to gallery.

**Do:**

**Create `conditions.html`:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Conditions &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
</head>
<body>
  <h1>Snow &amp; Trail Conditions</h1>
  <p>Check base depth, lift operations, and grooming updates before you head out.</p>
</body>
</html>
```

**Create `gallery.html`:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Gallery &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
</head>
<body>
  <h1>Wisconsin Winter &amp; Ski Hill Gallery</h1>
  <p>A look at Wisconsin&rsquo;s slopes, trails, and lodges.</p>
  <figure>
    <img src="images/granite-peak-slope.jpg" alt="Groomed ski run lined with snowy evergreens below a mountain ridge" width="800" height="420">
    <figcaption>Downhill slope &amp; evergreen ridge</figcaption>
  </figure>
  <figure>
    <img src="images/nordic-trail.jpg" alt="Groomed cross-country ski tracks through pine woods" width="800" height="420">
    <figcaption>Groomed cross-country Nordic trails</figcaption>
  </figure>
  <figure>
    <img src="images/ski-lodge.jpg" alt="Timber lodge with a deep snow-covered roof and lantern-lit porch at dusk" width="800" height="420">
    <figcaption>Base lodge &amp; warm-up area</figcaption>
  </figure>
</body>
</html>
```

**Create `hills.html`:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Ski Hills &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
</head>
<body>
  <h1>Wisconsin Ski Hills Directory</h1>
  <p>Downhill ski hills across northern and southern Wisconsin.</p>
  <!-- ===== COMPARISON TABLE ===== -->
  <h2>Compare the Hills</h2>
  <table>
    <caption>Wisconsin Ski Hill Comparison</caption>
    <thead>
      <tr>
        <th scope="col">Ski Hill</th>
        <th scope="col">Town</th>
        <th scope="col">Vertical Drop</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Granite Peak</th>
        <td>Wausau</td>
        <td>700 ft</td>
      </tr>
      <tr>
        <th scope="row">Cascade Mountain</th>
        <td>Portage</td>
        <td>460 ft</td>
      </tr>
      <tr>
        <th scope="row">Tyrol Basin</th>
        <td>Mount Horeb</td>
        <td>300 ft</td>
      </tr>
    </tbody>
  </table>
</body>
</html>
```

**In `index.html`, delete:**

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
<!-- ===== COMPARISON TABLE ===== -->
<h2>Compare the Hills</h2>
<table>
  <caption>Wisconsin Ski Hill Comparison</caption>
  <thead>
    <tr>
      <th scope="col">Ski Hill</th>
      <th scope="col">Town</th>
      <th scope="col">Vertical Drop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Granite Peak</th>
      <td>Wausau</td>
      <td>700 ft</td>
    </tr>
    <tr>
      <th scope="row">Cascade Mountain</th>
      <td>Portage</td>
      <td>460 ft</td>
    </tr>
    <tr>
      <th scope="row">Tyrol Basin</th>
      <td>Mount Horeb</td>
      <td>300 ft</td>
    </tr>
  </tbody>
</table>
```

**Create `lessons.html`:**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Lessons &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
</head>
<body>
  <h1>Ski &amp; Snowboard Lesson Inquiry</h1>
  <p>Submit your skill level and preferred Wisconsin ski hill.</p>
</body>
</html>
```

**Check:** The Home page is shorter; the other pages exist but have no links yet.

## Step 2 — Add the conditions table

**Say:** Same table pattern as before, with more columns. This table gets wider than a phone screen. Remember that.

**Do:**

**In `conditions.html`, add after line 10 (`<p>Check base depth, lift operations, and grooming updates before you `):**

```html
<table>
  <caption>Sample Conditions Report</caption>
  <thead>
    <tr>
      <th scope="col">Ski Hill</th>
      <th scope="col">Town</th>
      <th scope="col">Base Depth</th>
      <th scope="col">Runs Open</th>
      <th scope="col">Lifts Running</th>
      <th scope="col">Last Updated</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Granite Peak</th>
      <td>Wausau</td>
      <td>24 in</td>
      <td>18 of 21</td>
      <td>5 of 6</td>
      <td>7:00 AM</td>
    </tr>
    <tr>
      <th scope="row">Cascade Mountain</th>
      <td>Portage</td>
      <td>18 in</td>
      <td>30 of 36</td>
      <td>7 of 8</td>
      <td>7:15 AM</td>
    </tr>
    <tr>
      <th scope="row">Tyrol Basin</th>
      <td>Mount Horeb</td>
      <td>14 in</td>
      <td>16 of 18</td>
      <td>4 of 4</td>
      <td>6:45 AM</td>
    </tr>
  </tbody>
</table>
<p>Sample conditions shown. Check each hill&rsquo;s website for live snow reports.</p>
```

**Check:** Conditions page shows a six-column table.

## Step 3 — Add relative links

**Say:** href="hills.html" is a relative link: same folder, no domain. The link text names the destination. "Click here" tells a screen reader user nothing, which is a WCAG 2.4.4 failure.

**Do:**

**In `index.html`, add after line 45 (`</figure>`):**

```html
<p>Browse the <a href="hills.html">ski hill directory</a>, see the <a href="gallery.html">photo gallery</a>, or <a href="lessons.html">book a lesson</a>.</p>
```

**Check:** Three links work from the Home page.

## Step 4 — Add an external link

**Say:** An external link uses the full address. target="_blank" opens a new tab, and rel keeps the new page from reaching back into yours. Say "opens in a new tab" in the link text.

**Do:**

**In `index.html`, add after line 46 (`<p>Browse the <a href="hills.html">ski hill directory</a>, see the <a `):**

```html
<p>Planning a trip? Read the <a href="https://www.travelwisconsin.com/" target="_blank" rel="noopener noreferrer">Travel Wisconsin winter guide (opens in a new tab)</a>.</p>
```

**Check:** The link opens a new tab.

## Step 5 — Add a phone link

**Say:** tel: lets a phone start a call. Put the number in the visible text too.

**Do:**

**In `index.html`, add after line 49 (`<p>&copy; Wisconsin Ski Hills &amp; Winter Trails Guide</p>`):**

```html
<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
```

**Check:** Footer shows a phone link.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 3.2 starts from this Final.
