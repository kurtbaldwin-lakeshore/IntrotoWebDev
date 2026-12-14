# DT 3.1 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Split the long page into five pages

`conditions.html`

```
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

`gallery.html`

```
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

`hills.html`

```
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

`lessons.html`

```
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

## Step 2 — Add the conditions table

`conditions.html`

```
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

## Step 3 — Add relative links

`index.html`

```
<p>Browse the <a href="hills.html">ski hill directory</a>, see the <a href="gallery.html">photo gallery</a>, or <a href="lessons.html">book a lesson</a>.</p>
```

## Step 4 — Add an external link

`index.html`

```
<p>Planning a trip? Read the <a href="https://www.travelwisconsin.com/" target="_blank" rel="noopener noreferrer">Travel Wisconsin winter guide (opens in a new tab)</a>.</p>
```

## Step 5 — Add a phone link

`index.html`

```
<p>Trail Desk: <a href="tel:+19205550199">(920) 555-0199</a></p>
```
