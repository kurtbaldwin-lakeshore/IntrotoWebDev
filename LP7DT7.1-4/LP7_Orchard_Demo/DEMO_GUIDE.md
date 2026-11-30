# LP7 Demo Kit: Door County Cherry Orchard

Three folders, same three pages (index, about, contact) in each.

| Folder | Use it for |
|---|---|
| `1_Starter_No_CSS` | Your working copy for every demo. No CSS, no classes (only `id="main"` for the skip link). |
| `2_Inline_Styles_Version` | DT 7.1 opening: a stand-in for the students' LP6 site. 79 inline `style=` attributes across the 3 pages (Ctrl+F `style=` to count them live). |
| `3_Finished_Reference` | Check your work. Classed HTML plus `css/style.css`, commented, meets every LP7 formative requirement. |

## Which demo uses what

### DT 7.1: `<style>` tag and element selectors
- Open `2_Inline_Styles_Version/index.html`. Count `style=` with Ctrl+F.
- Add `<style>` in the head, build `body`, `h1`/`h2`/`h3`, `p`, `a`, `li`, `img`, then delete the matching inline attributes.
- Comma selector: `h1, h2, h3 { font-family: Georgia, serif; }`
- Cascade: two `h1` rules, then swap their order.
- Leftover-inline trap: leave one inline `style` on an `h1` and show it beating the style block.
- Extraction: new `css/` folder, `style.css`, `<link rel="stylesheet" href="css/style.css">`, then add the link to `about.html` and `contact.html`. Open `about.html` for the payoff.
- `img` rule has a real image to act on (`images/cherries.svg`).

### DT 7.2: classes, IDs, specificity, pseudo-classes
- `.intro`: one intro paragraph per page (the first `<p>`). On `index.html` there are also plain paragraphs to compare against.
- `.card` / `.highlight`: the three offer `div`s on `index.html` (`h3` + `p` in each). Put both classes on one card to show stacking.
- `a:hover` / `a:focus`: every page has links. Tab through them. The skip link is first.
- `:visited`: nav links go between the three pages.
- Specificity in DevTools: `p { color: red; }` plus `.intro { color: teal; }`, then inspect the intro paragraph. `#main` is already available as an ID selector.

### DT 7.3: box model
- `.card` with `width: 300px; padding: 20px;`, with and without `* { box-sizing: border-box; }`.
- Padding vs. margin: the cards (give them a background color, then compare).
- Margin collapsing: every `h2` is followed by a `p`.
- `margin: 0 auto`: use `main { max-width: 1100px; margin: 0 auto; }`. No wrapper div is needed.
- Borders: the table on `about.html` has no border attribute, so `th, td { border: 1px solid ...; }` and `border-collapse` are yours to demo.
- Touch targets: `nav a { padding: 0.5rem 1rem; }`.
- DevTools box model diagram: any element.

### DT 7.4: display and flexbox
- `display: inline`, `inline-block`, `block`: the `<span>U-Pick</span>` on `index.html` and the "Plan your visit" link.
- `display: flex` on `nav ul`: the vertical list becomes a horizontal bar, then add `gap`.
- `justify-content: space-between`: the `header` holds the site name and `nav` as siblings. Make the header flex and they split left/right with no logo span needed. (To follow the deck literally, add a `<span>` inside the `ul` instead.)
- `align-items: center`: also on the header.
- `flex-direction` and `gap`: the wrapper `div` around the three cards on `index.html` (comment marks it). Try `row` then `column`.
- Hero centering (`justify-content` + `align-items: center`): the `<section>` at the top of `index.html`; give it a `min-height`.

## Things in the finished CSS worth knowing
- `nav a:link, nav a:visited` and `.button:link, .button:visited` are written that way on purpose. A plain `a:link` rule is more specific than `nav a` or `.button`, so the nav text turns the wrong color. It's a real specificity example if you want one.
- The page has no JavaScript and no framework.

Images: `cherries.svg` is an original simple illustration, with alt text in the HTML.
