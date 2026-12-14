# DT 8.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Style the nav links

`css/style.css`

```
nav a {
  display: block;
  padding: 0.5rem 0.9rem;
  text-decoration: none;
  color: var(--color-primary);
  font-weight: 600;
  border-radius: 4px;
}

nav a:hover,
nav a:focus-visible {
  background-color: var(--color-primary);
  color: #FFFFFF;
}
```

## Step 2 — Style the current page

`css/style.css`

```
nav a[aria-current="page"] {
  border-bottom: 3px solid var(--color-accent);
}
```

## Step 3 — Show the skip link on focus

`css/style.css`

```
/* ===== ACCESSIBILITY ===== */
.skip-link {
  position: absolute;
  top: -120px;
  left: 0;
  background-color: var(--color-primary);
  color: #FFFFFF;
  padding: 0.75rem 1.25rem;
  text-decoration: none;
  font-weight: 700;
}

.skip-link:focus-visible {
  top: 0;
}
```

## Step 4 — Style the header and footer

`css/style.css`

```
/* ===== HEADER & FOOTER ===== */
header,
footer {
  background-color: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  padding: 0.75rem 0;
  color: var(--color-muted);
}

footer {
  border-top: 1px solid var(--color-border);
  border-bottom: none;
  margin-top: 2rem;
}
```

## Step 5 — Add a hero with a background image

`css/style.css`

```
/* ===== HERO ===== */
.hero {
  background-image: linear-gradient(rgba(11, 61, 84, 0.78), rgba(11, 61, 84, 0.78)), url("../images/granite-peak-slope.jpg");
  background-size: cover;
  background-position: center;
  color: #FFFFFF;
  padding: 2.5rem 1.5rem;
  border-radius: 6px;
  text-align: center;
}

.hero h1 {
  color: #FFFFFF;
}
```

`index.html`

```
<section class="hero">
```

`index.html`

```
</section>
```

## Step 6 — Add sticky header and a badge

`css/style.css`

```
header {
  position: sticky;
  top: 0;
  z-index: 10;
}

figure {
  position: relative;
}

.badge {
  position: absolute;
  top: 1.5rem;
  left: 1.5rem;
  background-color: var(--color-accent);
  color: #FFFFFF;
  font-weight: 700;
  font-size: 0.875rem;
  padding: 0.25rem 0.75rem;
  border-radius: 4px;
}
```

`index.html`

```
<span class="badge">Featured Hill</span>
```
