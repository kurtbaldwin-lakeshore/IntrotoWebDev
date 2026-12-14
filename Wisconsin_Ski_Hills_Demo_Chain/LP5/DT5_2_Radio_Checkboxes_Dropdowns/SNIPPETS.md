# DT 5.2 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Add a fieldset and legend

`lessons.html`

```
<fieldset>
  <legend>Skill Level</legend>
</fieldset>
```

## Step 2 — Add the radio buttons

`lessons.html`

```
<input type="radio" id="lvl-beginner" name="level" value="beginner">
<label for="lvl-beginner">Beginner</label>
<input type="radio" id="lvl-intermediate" name="level" value="intermediate">
<label for="lvl-intermediate">Intermediate</label>
```

## Step 4 — Add a dropdown

`lessons.html`

```
<label for="hill-select">Preferred Ski Hill:</label>
<select id="hill-select" name="hill">
  <option value="">-- Select a hill --</option>
</select>
```

## Step 5 — Group options with optgroup

`lessons.html`

```
<optgroup label="Northwoods">
  <option value="granite-peak">Granite Peak</option>
</optgroup>
<optgroup label="Southern Wisconsin">
  <option value="cascade">Cascade Mountain</option>
  <option value="tyrol-basin">Tyrol Basin</option>
</optgroup>
```
