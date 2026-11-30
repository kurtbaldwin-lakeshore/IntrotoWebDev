# LP8 Demo Kit: Door County Cherry Orchard

Same orchard site as LP7, now at the "design system" stage. Three pages (index, about, contact) in every folder.

| Folder | Use it for |
|---|---|
| `1_Starter_From_LP7` | Your working copy for DT 8.1 to 8.4. It is the LP7 finished stylesheet, unchanged (31 hard-coded hex values, no custom properties, no `:root`), plus the HTML the LP8 slides say already exists: `aria-current="page"` on the nav, `class="skip-link"` on the skip link, and a contact form. No Google Fonts link yet. |
| `2_Finished_Reference` | Check your work. Meets every Checkpoint 3 requirement. Lighthouse accessibility 100 on all three pages (measured locally). |
| `3_Audit_Broken_Site` | DT 8.5 audit demo: the finished site with eight planted problems. `ANSWER_KEY.txt` says which audit step finds each. |
| `CONTRAST_TABLE.md` | Every color pair in the finished site with its ratio, for the WebAIM step. |

Fonts load from Google, so you need internet for Playfair Display and Open Sans to show. Offline you see the Georgia/Arial fallbacks, which is also a handy way to show what a fallback stack does.

---

## DT 8.1: Stylesheet organization and custom properties

1. **Recap.** Open `1_Starter_From_LP7/css/style.css`. This is the LP7 stylesheet. Ctrl+F `#` and show the repeated hex values (`#0D7A8A` six times, `#0B3D54` five, `#FFFFFF` nine).
2. **box-sizing reset.** It is already the first rule. See the note under "Deck inconsistencies" below.
3. **Section comments.** The LP7 banners are close to the slide. Reorder them to match the slide (BOX-SIZING, CUSTOM PROPERTIES, GLOBAL/BASE, TYPOGRAPHY, LAYOUT, NAVIGATION, COMPONENTS). The finished reference shows the end result.
4. **Define `:root`.** Add the properties from the slide (`--color-primary`, `--color-accent`, `--color-text`, `--color-bg`, `--color-surface`, `--font-heading`, `--font-body`, `--space-md`). The finished file also has `--color-primary-dark`, `--color-highlight`, `--color-muted`, `--color-border`, `--color-error`.
5. **var() in action.** Replace `#0D7A8A` with `var(--color-primary)` using Find and Replace, then `#0B3D54`, `#FFFFFF` and the rest. Reload all three pages.
6. **The payoff.** Change `--color-primary` to another color (try `#7A2E8A`), save, and flip through all three pages. One line changed, every page updated.
7. **Fallback value.** Write `color: var(--color-nope, hotpink);` once to show `var(--name, fallback)`, then delete it.
8. **Accessibility spotlight.** Contrast fix in one line: set `--color-accent` to `#E8A090`, reload, and the links fail contrast on every page. Run the WebAIM checker on it, then put the value back.

## DT 8.2: Typography scale, Google Fonts, container

1. **The scale.** The starter already has h1 2.5rem, h2 1.8rem, h3 1.3rem from LP7. Add the weights and line-heights from the slide (`700 / 1.2`, `600 / 1.3`, `600 / 1.4`), `p`, and `small { font-size: 0.875rem; }`. `small` is used once, on `index.html` (the photo credit).
2. **Body line-height.** Add `line-height: 1.6` (unitless) to `body` and compare with the old look.
3. **Google Fonts.** The finished `index.html` head shows the three link tags (two `preconnect`, one stylesheet). Paste them into the `<head>` of all three pages, above the stylesheet link. The comment in each starter head marks the spot. The kit uses Playfair Display (headings) and Open Sans (body), weights 600/700 and 400/700.
4. **Font stack.** Set `--font-heading: "Playfair Display", Georgia, serif;` and `--font-body: "Open Sans", Arial, sans-serif;`. Three layers each. Disconnect from the internet (or rename a font) to show the fallback.
5. **The container pattern.** In the starter, `main` carries the `max-width` and `margin: 0 auto` from LP7. Move those into `.container` and wrap content in `<div class="container">` in `main`, `header` and `footer`. The finished HTML shows the final structure. The header's `.container` is the flex container for the logo and nav.
6. **WCAG 1.4.4.** Chrome Settings, Appearance, Font size to Large, reload. Everything scales because it is all rem.
7. **WCAG 1.4.12.** Body line-height 1.6 already meets the 1.5 minimum.

## DT 8.3: Navigation, backgrounds, focus states

1. **Structure review.** The starter HTML already has `<nav>` with `<ul>`, `aria-current="page"` on the current link, and `class="skip-link"` with `<main id="main">`. Nothing to add in the HTML.
2. **Nav styling.** The starter already has the flex nav and hover/focus-visible from LP7. Add `nav a[aria-current="page"]` (finished: gold bottom border). Reserve space with a transparent `border-bottom` on every link so the layout doesn't jump.
3. **Specificity trap (teaching moment).** If you type the slide's `nav a { color: ... }`, nothing changes: `a:link` is more specific than `nav a`. That is why the file uses `nav a:link, nav a:visited`. The same trap hits `.skip-link { color: #fff }`, so the finished file writes `.skip-link:link, .skip-link:visited`.
4. **Current-page color.** The slide uses `--color-accent` for the marker. On this navy header that is only about 2:1, so the kit uses a gold `--color-highlight`. Good talking point: the marker is information, so it needs 3:1.
5. **Skip link.** Before adding any rule, show it sitting visible at the top of the page. Add the `.skip-link` rule (`top: -100%`), reload (hidden), then add `.skip-link:focus-visible { top: 0; }`. Tab once to reveal it, press Enter, and focus jumps to `<main>`.
6. **:focus-visible.** The starter already has the global ring from LP7. Move it into a FOCUS STYLES section. Tab through the nav, then click a link with the mouse: ring for keyboard, none for mouse. Show the header exception (white ring on navy, `header *:focus-visible`).
7. **Backgrounds.** Wrap "Why Door County?" in `<section class="surface">` and add `.surface { background-color: var(--color-surface); padding: 3rem 0; }`. Then put `class="hero"` on the top section, then `class="hero hero-photo"` and add the gradient plus `url("../images/hero.jpg")`. Swap the order inside `background-image` to show the overlay disappearing under the image. In the finished file, `.hero` text is forced white because the base paragraph color is dark gray.
8. **Overlay contrast.** The 55% black overlay keeps white text at 4.7:1 even over a white pixel (see CONTRAST_TABLE.md).

## DT 8.4: Styling forms

Use `1_Starter_From_LP7/contact.html`. The form is plain `div` wrappers with labels, a text, email, select, number, textarea, checkbox and submit button.

1. **Show the problem first.** Open the unstyled form: controls use a different font, odd sizes, inconsistent borders.
2. **Reset rule.** Add the slide's `input, textarea, select { font-family: inherit; font-size: 1rem; width: 100%; ... }`. Point out the font change in the textarea and select.
3. **The checkbox bug.** The slide's rule stretches the checkbox to 100% width. Fix it live with `input:not([type="checkbox"])` and give the checkbox its own small size. The finished CSS has this.
4. **Layout.** `form { display: flex; flex-direction: column; gap: 1.5rem; }`, then add `class="form-field"` to each field `div` with `display: flex; flex-direction: column;` for labels above inputs. The checkbox row uses `class="form-check"`.
5. **Focus.** The global `*:focus-visible` already covers inputs. Tab through the whole form.
6. **Submit button.** Default, hover and `:focus-visible` states, plus `transition: background-color 0.2s ease`.
7. **Error state (accessibility spotlight).** Paste this into the form to show text plus color:
   `<input type="email" id="email" name="email" aria-invalid="true" aria-describedby="email-error">` and `<p class="error-text" id="email-error">Please enter a valid email address.</p>` The finished CSS already styles both.
8. **Validate.** Run the HTML validator on `contact.html` (zero errors expected).

## DT 8.5: Full accessibility audit and Checkpoint 3

Use `3_Audit_Broken_Site` for the video, ideally pushed to GitHub Pages so Lighthouse runs on a live URL as the assignment requires.

| Step | Where to demo it |
|---|---|
| 1. HTML validate | Broken site: three messages (no `lang`, `h4` skipping a level, `img` without `alt`). Then the finished site: clean. |
| 2. CSS validate | Upload `2_Finished_Reference/css/style.css` to jigsaw.w3.org. I checked it with the Nu validator's CSS checker (zero errors); I couldn't reach the jigsaw validator from here, so run it once before recording. |
| 3. Contrast | `CONTRAST_TABLE.md`. In the broken site, `.intro` is `#A9B0BC` on `#F7FBFC`, 2.09:1. |
| 4. Lighthouse | Measured accessibility scores: broken index 91, about 88, contact 90; finished 100 on all pages. Failures named in `ANSWER_KEY.txt`. |
| 5. Keyboard | Broken site: no visible focus ring anywhere, and the skip link points at a missing id. Finished site: the ring and skip link work. |
| 6. Screen reader | Broken site: the headings list (h2 then h4), the links list ("click here"), the email field read with no name. |

Checkpoint 3 requirements slide, mapped to the finished site: external `style.css` on every page, section comments, 8+ custom properties used with `var()`, box-sizing first, Google Font with a three-layer stack, rem type scale, flex nav with hover/focus-visible/`aria-current`, global `*:focus-visible`, skip link that appears on focus, `.container`, contrast documented (CSS header comment and CONTRAST_TABLE.md), Lighthouse 100.

---

## Deck inconsistencies I noticed (kit follows the assignment)
- **box-sizing vs `:root` order.** DT 8.1 slide 3 lists CUSTOM PROPERTIES first, but takeaway #2 and the assignment say the box-sizing reset is the first rule. The kit puts box-sizing first.
- **Form border `#CCC`.** The DT 8.4 slide uses `1px solid #CCC` (about 1.6:1 on white). WCAG 1.4.11 wants 3:1 for form-field borders, so the kit uses `#5F7480` (4.7:1). If you type the slide's value on camera, you may want to mention it.
- **Current-page marker color.** The slide's accent color does not contrast with a navy header (see DT 8.3 step 4).
- **`*:focus { outline: none; }`.** The slide pattern is in the kit as shown. It only works because `*:focus-visible` follows it, so the order matters.

## Other things worth knowing
- The finished CSS has a `max-width: 600px` block so the table and header fit at 375px (no horizontal scroll). Responsive design is formally taught in LP9.
- `hero.jpg` and `cherries.svg` are original illustrations made for this kit.
- No JavaScript and no framework.
