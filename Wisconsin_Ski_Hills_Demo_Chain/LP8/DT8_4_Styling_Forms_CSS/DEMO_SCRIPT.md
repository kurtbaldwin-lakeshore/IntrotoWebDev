# DT 8.4 — Styling Forms with CSS

**Goal:** Make the form look like part of the site.

**Work in:** `LP8/DT8_4_Styling_Forms_CSS/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 8.3 Final (identical to this DT's starter)
**You should end with:** `LP8/DT8_4_Styling_Forms_CSS/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Style the form container and labels

**Say:** A flex column stacks the controls. Labels are bold.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
/* ===== FORMS ===== */
form {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
  max-width: 600px;
  background-color: var(--color-surface);
  padding: 1.5rem;
  border: 1px solid var(--color-border);
  border-radius: 6px;
}

label {
  font-weight: 600;
}
```

**Check:** The form is a card.

## Step 2 — Reset the inputs

**Say:** font-family: inherit is the single most common form mistake. Inputs use the system font unless told otherwise.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
input,
select,
textarea {
  font-family: inherit;
  font-size: 1rem;
  padding: 0.55rem 0.75rem;
  border: 1px solid var(--color-muted);
  border-radius: 4px;
  width: 100%;
}

input[type="radio"] {
  width: auto;
}
```

**Check:** Inputs match the page font.

## Step 3 — Limit textarea resizing

**Say:** resize: vertical stops people from stretching it sideways and breaking the layout.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
textarea {
  resize: vertical;
}
```

**Check:** Textarea resizes vertically only.

## Step 4 — Style the button and its states

**Say:** Default, hover, and focus-visible: all three.

**Do:**

**In `css/style.css`, add at the end of the file:**

```css
button[type="submit"],
input[type="submit"] {
  align-self: flex-start;
  background-color: var(--color-primary);
  color: #FFFFFF;
  font-family: inherit;
  font-size: 1rem;
  font-weight: 700;
  padding: 0.7rem 1.4rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button[type="submit"]:hover,
button[type="submit"]:focus-visible {
  background-color: var(--color-accent);
}
```

**Check:** Button changes color on hover and focus.

## Step 5 — Tab through the form

**Say:** Check that focus rings are visible on every control.

**Do:** No code. Tab through the form.

**Check:** Every control has a visible ring.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 8.5 starts from this Final.
