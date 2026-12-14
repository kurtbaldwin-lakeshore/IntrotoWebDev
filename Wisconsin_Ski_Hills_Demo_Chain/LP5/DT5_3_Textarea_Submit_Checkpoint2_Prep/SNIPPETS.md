# DT 5.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add a labeled textarea

`lessons.html`

```
<label for="trail-notes">Lesson Goals &amp; Equipment Notes:</label>
<textarea id="trail-notes" name="notes" rows="4"></textarea>
```

## Step 2 — Show the common textarea mistake

`(demo)`

```
<!-- Wrong: not self-closing -->
<textarea id="trail-notes" name="notes" rows="4" />
```

## Step 3 — Swap the input for a button

`lessons.html`

```
<button type="submit">Submit Lesson Request</button>
```
