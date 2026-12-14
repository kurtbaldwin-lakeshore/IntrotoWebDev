# DT 5.1 — The form Element & Text Inputs

**Goal:** Start the lesson-inquiry form with labeled name and email fields.

**Work in:** `LP5/DT5_1_Form_Element_Text_Inputs/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 4.4 Final (identical to this DT's starter)
**You should end with:** `LP5/DT5_1_Form_Element_Text_Inputs/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add the form element

**Say:** action says where data goes and method says how. We use # for now because we have no server.

**Do:**

**In `lessons.html`, add after line 23 (`<p>Submit your skill level and preferred Wisconsin ski hill.</p>`):**

```html
<form action="#" method="post">
</form>
```

**Check:** No visible change yet.

## Step 2 — Add a labeled name field

**Say:** The label for must match the input id. name is what the server receives. required stops an empty submission. Click the label to show it focuses the field.

**Do:**

**In `lessons.html`, add after line 24 (`<form action="#" method="post">`):**

```html
<label for="skier-name">Full Name:</label>
<input type="text" id="skier-name" name="skier_name" required>
```

**Check:** Clicking the label puts the cursor in the field.

## Step 3 — Add a labeled email field

**Say:** type="email" gives you a phone email keyboard and a free format check.

**Do:**

**In `lessons.html`, add after line 26 (`<input type="text" id="skier-name" name="skier_name" required>`):**

```html
<label for="skier-email">Email Address:</label>
<input type="email" id="skier-email" name="skier_email" required>
```

**Check:** Email field shows.

## Step 4 — Add a submit button and test

**Say:** We use input type="submit" for now. Click it empty to show the built-in message. No JavaScript needed.

**Do:**

**In `lessons.html`, add after line 29 (`<input type="email" id="skier-email" name="skier_email" required>`):**

```html
<input type="submit" value="Send">
```

**Check:** Browser says "Please fill out this field."

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 5.2 starts from this Final.
