# DT 5.2 — Radio Buttons, Checkboxes & Dropdowns

**Goal:** Add grouped radio buttons and a dropdown with groups.

**Work in:** `LP5/DT5_2_Radio_Checkboxes_Dropdowns/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 5.1 Final (identical to this DT's starter)
**You should end with:** `LP5/DT5_2_Radio_Checkboxes_Dropdowns/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add a fieldset and legend

**Say:** fieldset groups related controls. legend asks the group question. A screen reader reads it before each option.

**Do:**

**In `lessons.html`, add after line 30 (`<input type="email" id="skier-email" name="skier_email" required>`):**

```html
<fieldset>
  <legend>Skill Level</legend>
</fieldset>
```

**Check:** A box with the title "Skill Level."

## Step 2 — Add the radio buttons

**Say:** Same name groups them so only one can be chosen. Each has its own value, or the server gets "on".

**Do:**

**In `lessons.html`, add after line 32 (`<legend>Skill Level</legend>`):**

```html
<input type="radio" id="lvl-beginner" name="level" value="beginner">
<label for="lvl-beginner">Beginner</label>
<input type="radio" id="lvl-intermediate" name="level" value="intermediate">
<label for="lvl-intermediate">Intermediate</label>
```

**Check:** Only one radio can be selected.

## Step 3 — Click a label

**Say:** Click the word Beginner. The radio selects. A bigger click target helps everyone, including people with tremors.

**Do:** No code. Click the label text instead of the circle.

**Check:** Label click selects the radio.

## Step 4 — Add a dropdown

**Say:** select holds option items. The first empty option forces a deliberate choice.

**Do:**

**In `lessons.html`, add after line 38 (`</fieldset>`):**

```html
<label for="hill-select">Preferred Ski Hill:</label>
<select id="hill-select" name="hill">
  <option value="">-- Select a hill --</option>
</select>
```

**Check:** Dropdown shows "-- Select a hill --".

## Step 5 — Group options with optgroup

**Say:** optgroup labels groups in a long list.

**Do:**

**In `lessons.html`, add after line 41 (`<option value="">-- Select a hill --</option>`):**

```html
<optgroup label="Northwoods">
  <option value="granite-peak">Granite Peak</option>
</optgroup>
<optgroup label="Southern Wisconsin">
  <option value="cascade">Cascade Mountain</option>
  <option value="tyrol-basin">Tyrol Basin</option>
</optgroup>
```

**Check:** Options appear under two headings.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 5.3 starts from this Final.
