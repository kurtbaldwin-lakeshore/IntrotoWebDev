# DT 5.3 — Textarea, Submit & Form Accessibility

**Goal:** Finish the form and run an accessibility check.

**Work in:** `LP5/DT5_3_Textarea_Submit_Checkpoint2_Prep/demonstrate` (open this folder in VS Code and start Live Server)
**Starts from:** DT 5.2 Final (identical to this DT's starter)
**You should end with:** `LP5/DT5_3_Textarea_Submit_Checkpoint2_Prep/final` (see Final for the finished code)

## Before you start

1. Reset: copy `starter` over `demonstrate` (see `reset.sh` / `reset.bat` in the top folder).
2. Open the `demonstrate` folder in VS Code and start Live Server.
3. Put the browser and the editor side by side. Keep DevTools closed until a step calls for it.

## Step 1 — Add a labeled textarea

**Say:** textarea is for multi-line text. rows sets the height. It needs both opening and closing tags.

**Do:**

**In `lessons.html`, add after line 50 (`</select>`):**

```html
<label for="trail-notes">Lesson Goals &amp; Equipment Notes:</label>
<textarea id="trail-notes" name="notes" rows="4"></textarea>
```

**Check:** A multi-line box.

## Step 2 — Show the common textarea mistake

**Say:** Writing textarea as self-closing breaks everything after it. This is a classic.

**Do (demo only, not saved in Final):**

```
<!-- Wrong: not self-closing -->
<textarea id="trail-notes" name="notes" rows="4" />
```

**Check:** Layout breaks until fixed.

## Step 3 — Swap the input for a button

**Say:** button type="submit" can hold text and icons. Both work, but button is more flexible. Keep the label specific.

**Do:**

**In `lessons.html`, replace:**

```html
<input type="submit" value="Send">
```

**with:**

```html
<button type="submit">Submit Lesson Request</button>
```

**Check:** Button reads "Submit Lesson Request."

## Step 4 — Tab through the form

**Say:** Tab through every control. The order should match the visual order. Every control has a visible label and a focus.

**Do:** No code. Tab through the form.

**Check:** Tab order is name, email, level, hill, notes, button.

## When you finish

1. Compare your work with `final`: in a terminal run `diff -r demonstrate final` (Mac/Linux) or use VS Code: select both folders > Compare Selected.
2. Reset `demonstrate` from `starter` for the next class.
3. Next: DT 6.1 starts from this Final.
