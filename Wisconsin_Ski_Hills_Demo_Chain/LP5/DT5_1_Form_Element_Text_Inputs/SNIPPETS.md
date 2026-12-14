# DT 5.1 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add the form element

`lessons.html`

```
<form action="#" method="post">
</form>
```

## Step 2 — Add a labeled name field

`lessons.html`

```
<label for="skier-name">Full Name:</label>
<input type="text" id="skier-name" name="skier_name" required>
```

## Step 3 — Add a labeled email field

`lessons.html`

```
<label for="skier-email">Email Address:</label>
<input type="email" id="skier-email" name="skier_email" required>
```

## Step 4 — Add a submit button and test

`lessons.html`

```
<input type="submit" value="Send">
```
