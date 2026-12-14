# DT 8.4 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Style the form container and labels

`css/style.css`

```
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

## Step 2 — Reset the inputs

`css/style.css`

```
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

## Step 3 — Limit textarea resizing

`css/style.css`

```
textarea {
  resize: vertical;
}
```

## Step 4 — Style the button and its states

`css/style.css`

```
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
