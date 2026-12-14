# DT 4.3 — Snippets (paste backup)

Use these only if a live take goes wrong. Each block matches a step in DEMO_SCRIPT.md.

## Step 1 — Start a repository

`(demo)`

```
git init
git add .
git commit -m "Add multi-page ski guide"
```

## Step 2 — Make a real edit

`index.html`

```
<title>Home &mdash; Wisconsin Ski Hills &amp; Winter Trails Guide</title>
```

## Step 3 — Check status

`(demo)`

```
git status
```

## Step 4 — Stage the change

`(demo)`

```
git add .
```

## Step 5 — Commit with a clear message

`(demo)`

```
git commit -m "Give home page a descriptive title"
git log --oneline
```
