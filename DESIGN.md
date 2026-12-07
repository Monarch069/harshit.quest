---
name: Harshit Joshi
description: Personal site of a Mathematics and Computing student. Warm charcoal and gold, with each project shown through its method.
colors:
  bg: "#131311"
  bg-2: "#1c1c1a"
  bg-3: "#20201d"
  text: "#e5e2de"
  text-2: "#d0c5b4"
  muted: "#998f80"
  line: "#4d4639"
  accent: "#f2ce85"
  btn-hover: "#ffedce"
  on-btn: "#402d00"
  band: "#f2ce85"
  on-band: "#402d00"
  code: "#e9efff"
  bg-light: "#f4f3ef"
  bg-2-light: "#ecebe6"
  bg-3-light: "#e5e3dc"
  text-light: "#1e1b16"
  text-2-light: "#4d4639"
  muted-light: "#6b6152"
  line-light: "#d1cdc3"
  accent-light: "#7a5900"
  btn-hover-light: "#5c4300"
  on-btn-light: "#fff8ee"
  code-light: "#2c4a75"
typography:
  display:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 1.6rem + 3.8vw, 4rem)"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.024em"
  display-page:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.25rem, 1.6rem + 2.4vw, 3.25rem)"
    fontWeight: 600
    lineHeight: 1.08
    letterSpacing: "-0.022em"
  headline:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.75rem, 1.2rem + 1.7vw, 2.5rem)"
    fontWeight: 500
    lineHeight: 1.16
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "28px"
    fontWeight: 500
    lineHeight: "34px"
    letterSpacing: "-0.4px"
  title-page:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "24px"
    fontWeight: 500
    lineHeight: "30px"
    letterSpacing: "-0.3px"
  lede:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "20px"
    fontWeight: 400
    lineHeight: "30px"
  body:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: "24px"
  body-page:
    fontFamily: "Commissioner, ui-sans-serif, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 400
    lineHeight: "28px"
  label:
    fontFamily: "Source Code Pro, ui-monospace, Menlo, monospace"
    fontSize: "12px"
    fontWeight: 500
    lineHeight: "16px"
    letterSpacing: "0.6px"
  meta:
    fontFamily: "Source Code Pro, ui-monospace, Menlo, monospace"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: "20px"
    letterSpacing: "0.2px"
rounded:
  sm: "4px"
  DEFAULT: "8px"
  md: "12px"
  full: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  2xl: "48px"
  3xl: "64px"
  section: "96px"
components:
  button-primary:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.on-btn}"
    rounded: "{rounded.full}"
    padding: "10px 24px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.btn-hover}"
  button-ghost:
    textColor: "{colors.text}"
    rounded: "{rounded.full}"
    padding: "10px 24px"
    height: "44px"
  cover-label:
    textColor: "{colors.text}"
    rounded: "{rounded.full}"
    padding: "5px 12px"
  edu-card:
    backgroundColor: "{colors.bg-3}"
    rounded: "{rounded.sm}"
    padding: "32px"
  callout:
    backgroundColor: "{colors.bg-2}"
    rounded: "{rounded.DEFAULT}"
    padding: "16px 20px"
  contact-band:
    backgroundColor: "{colors.band}"
    textColor: "{colors.on-band}"
    padding: "64px 24px"
  code-inline:
    backgroundColor: "{colors.bg-3}"
    textColor: "{colors.code}"
    rounded: "{rounded.sm}"
---

# Design System: Harshit Joshi

## Overview

**Creative North Star: "The Lit Workbench"**

A dark, warm workroom where one gold lamp lights the work. The ground is warm charcoal, the type is a single humanist sans, and gold marks the few things that matter: the name, the project titles, the primary action, and a full-bleed contact band at the foot of every page. The work presents itself as schematic covers of each project's mechanism, tilted on the bench like drawings. It is never shown as screenshots or as a grid of skill badges.

The layout is calm and ruled. Content sits in one 72rem frame. Sections are separated by hairlines, and lists are ruled two-line rows (title left, method and date right) instead of cards. Depth is almost absent. Only the covers cast a shadow, because they are the only objects on the bench. Everything else is flat, separated by tone (`bg` to `bg-3`) and by hairlines in `line`.

The design comes from the user's Stitch export. The build keeps its palette, type pairing, radius and spacing scales. It replaces the export's icon font, CDN fonts and status kicker with self-hosted fonts, drawn mask icons and a plain status line. Dark is the default theme. A paper-and-bronze light variant follows `prefers-color-scheme`. There is no JavaScript.

**Key Characteristics:**
- Warm charcoal ground, gold as the single accent, with a bronze light variant.
- Commissioner for everything readable. Source Code Pro only for labels, dates and captions.
- Pill actions, ruled rows and hairline section breaks. Cards are rare.
- Tilted schematic covers carry the only shadow and the only authored motion.
- Every text pair is at least 4.5:1 in both themes.

## Colors

The palette is warm and low-chroma: charcoal and parchment neutrals, with one saturated gold that turns bronze on paper.

### Primary
- **Lamp Gold** (`accent`): the name (h1), project titles, skills terms, links, the focus ring, selection, the status dot, list markers and the primary pill. On charcoal it measures 12.35:1.
- **Bronze** (`accent-light`): Lamp Gold's light-theme replacement in every role. The lowest pair is 5.02:1, on `bg-3-light`.
- **Gold Band** (`band` / `on-band`): the contact band's fill and ink. These values are **theme-invariant**: the band stays gold with deep brown ink (8.75:1) in both themes. Keep `band` as its own token even though its value matches the dark `accent`.

### Neutral
- **Warm Charcoal** (`bg`) / **Paper** (`bg-light`): page ground.
- **Bench** (`bg-2`) / (`bg-2-light`): blockquote callouts. In dark it is also the cover fill.
- **Raised Bench** (`bg-3`) / (`bg-3-light`): the education card and inline code.
- **Parchment** (`text`) / **Ink** (`text-light`): headings, emphasis and the primary voice.
- **Faded Parchment** (`text-2`) / (`text-2-light`): body copy, nav, the lede and descriptions.
- **Ash** (`muted`) / (`muted-light`): dates, captions, the breadcrumb, table heads and inner-page subtitles. The lowest pair in the system is `muted-light` on `bg-3-light`, at 4.73:1.
- **Hairline** (`line`) / (`line-light`): every rule, border and divider.
- **Pale Code Blue** (`code`) / (`code-light`): inline code text only.

### Named Rules
**The One Lamp Rule.** Gold is the only hue. Neutrals stay warm. The only other tones are the code blue and the hues drawn inside the covers.

**The Covers Stay Dark Rule.** Cover art, cover borders and the label pills on covers keep their dark values in both themes. In light mode they read as dark plates on paper. Do not theme the covers.

**The Measured Pair Rule.** Any new text and ground pair must reach 4.5:1 in both themes before it ships. The existing floor is 4.73:1.

## Typography

**Display Font:** Commissioner (with ui-sans-serif, system-ui), self-hosted variable woff2, weights 400 to 700
**Body Font:** Commissioner
**Label/Mono Font:** Source Code Pro (with ui-monospace, Menlo), self-hosted woff2, weights 400 to 500

**Character:** One humanist grotesque that runs from a tight, gold 64px name down to 15px body, with a monospace kept for metadata: dates, section heads over ruled lists, table heads, and the status line.

### Hierarchy
- **Display** (`display`): the home h1 only, in gold.
- **Display Page** (`display-page`): inner-page h1, in gold.
- **Headline** (`headline`): the first paragraph of About, a statement set as a headline in `text`. The contact email uses the same voice at `clamp(1.6rem, 1rem + 2.6vw, 2.5rem)`.
- **Title** (`title`): project row titles and the education card title.
- **Title Page** (`title-page`): h2 on inner pages, sentence case, in `text`.
- **Lede** (`lede`): the hero introduction (max 34ch) and About body copy (max 60ch). Skills terms use 18px/26px at every width. Definitions step up to 18px/26px at 48rem.
- **Body** (`body`): the default base size. Inner pages step up to **Body Page** (`body-page`), with the measure capped at 44rem.
- **Label** (`label`, uppercase): the header status, visible home h2s over ruled lists (Projects, Skills), table heads and the breadcrumb.
- **Meta** (`meta`): project dates in `muted`. The covers caption uses the same face at 12px/16px, regular weight, without uppercase.

### Named Rules
**The Headings Not Kickers Rule.** A mono label may name a ruled list it sits directly above, or carry metadata (status, table heads, breadcrumb, dates). It never sits above a heading as an eyebrow. Sections whose content leads on its own (About, Contact) keep their h2 visually hidden for the outline and anchors.

**The Balanced Wrap Rule.** h1 to h3 use `text-wrap: balance`. Paragraphs, list items and definitions use `text-wrap: pretty`.

## Layout

There is one shared frame: `max-width: calc(72rem + 2 × gutter)`, centred, with the gutter in padding. The gutter is 24px and becomes 48px at 48rem. The header, the home sections and inner pages all align to this frame. Inner-page prose is capped at 44rem; tables may run full width and scroll horizontally.

- **Home hero:** one column. At 64rem it becomes a 1fr/1fr grid (identity left, collage right) with a 64px gap and 64px/96px block padding.
- **Collage:** a 12-column grid with a 16px gap. Sera spans 7 columns, CeresAstro 5 (3:4 aspect, lifted 16px) and EcoCell 8, starting at column 3 and pulled up 24px. The caption spans the full width and is right-aligned.
- **Sections:** hairline `border-top` with 48px block padding, 96px at 64rem. The visible h2 sits 32px above its list.
- **Ruled rows:** project rows and the skills list switch to a `5fr 7fr` split at 48rem, with a 32px column gap. Rows have 32px block padding (skills rows 20px) and a hairline below each.
- **About:** at 64rem it is `5fr 7fr`, with the education card ordered first (left).
- **Contact band:** pushed to the page foot with `margin-top: auto` on a flex column. It runs full bleed, outside the frame.
- **Breakpoints:** 40rem (table date cells stop wrapping), 48rem, 64rem.
- **Spacing:** steps of 4 and 8, from 4px to 96px (see `spacing`). Tap targets are at least 44px (pills) or padded with 10px block padding (nav, band links, breadcrumb).

## Elevation & Depth

The system is flat. Depth comes from tone (`bg` → `bg-2` → `bg-3`) and hairlines. Exactly one object casts a shadow: the project cover.

### Shadow Vocabulary
- **Cover drop, dark** (`box-shadow: 0 22px 44px -18px rgb(0 0 0 / 70%)`): under tilted covers only.
- **Cover drop, light** (`box-shadow: 0 22px 44px -20px rgb(64 45 0 / 35%)`): the same role, as a warm brown shadow on paper.

### Named Rules
**The One Object Rule.** Only covers lift. Cards, pills, the band and callouts are flat.

## Shapes

The shapes follow the Stitch radius scale. Pills (`full`) are for actions, cover labels and the skip link. Covers are softly rounded (`md`). Callouts use `DEFAULT`. The education card and inline code are nearly square (`sm`). The status dot and avatar are circles. Borders are always 1px. The covers tilt at -3°, +3° and +1°, and that tilt is the system's one deliberate break from the grid.

Icons are drawn, never typed. Four stroked arrows (down, right, left, out-arrow) are stored as SVG data URIs in `--i-down`, `--i-right`, `--i-left` and `--i-out`. They are painted with `background: currentColor` through `mask`, so they inherit text colour. This is the only icon method available: ssg strips inline `<svg>`.

## Components

### Buttons (pill links)
Confident, but there are only two.
- **Shape:** full pill (999px), min-height 44px, padding 10px 24px, weight 500, 8px icon gap.
- **Primary:** `accent` fill with `on-btn` ink. On hover the fill moves to `btn-hover` (lighter gold in dark, darker bronze in light). 150ms ease-out.
- **Ghost:** 1px `line` border with `text` ink and a trailing down-arrow mask. On hover the border and ink turn `accent`.
- **Focus:** the global ring, 2px solid `accent` offset 3px.
- These are `<a>` elements written as Markdown links inside an HTML wrapper. ssg does not allow `<button>`.

### Navigation
- **Header:** status line on the left, with an 8px gold dot and a mono label in `text-2`. Links sit on the right: Home, Projects, Contact, in `text-2` with a 24px gap and 10px block padding. Hover turns them `accent`. The header wraps on narrow screens (status above links). There is no hamburger menu.
- **Breadcrumb (inner pages):** a mono label in `muted` with a left-arrow mask. Hover turns it `accent`.

### Project Cover (signature)
- A link wrapping a schematic SVG. Images are 4:3 (CeresAstro 3:4), with a 12px radius, a 1px `#4d4639` border and the cover drop shadow, rotated by `--tilt`.
- The label pill sits bottom-left (CeresAstro top-left): `rgb(19 19 17 / 88%)` fill, `#e5e2de` ink, 13px/18px weight 500, with a trailing right-arrow mask.
- **Hover / focus:** the cover rotates to 0° and scales to 1.015 over 260ms on `cubic-bezier(.16, 1, .3, 1)`. The label arrow nudges 2px.
- **Load:** covers `settle` from 0° and 36px lower into their tilt over 1100ms on the same ease, with `backwards` fill and a 0 / 90 / 180ms stagger. This is the page's only authored motion. It is removed under `prefers-reduced-motion`, as are all transitions.
- **Art:** dark-plate schematics (fill `#1C1C1A`, gold and parchment strokes) with **no text inside**. SVG loaded through `<img>` cannot use the page fonts, so names live in the HTML label. Covers are illustrations and always carry the caption "Covers are schematic illustrations, not project data."

### Ruled Row (projects list)
- The title (`title`, gold) has a trailing right-arrow mask that nudges 3px on hover, and the title gains an underline. The description is in `text-2` (max 60ch). The date is in `meta`, `muted`.
- Rows have a hairline above the list and below each row. There are no cards and no backgrounds.

### Definition Rows (skills)
- The `dt` is in gold, 18px/26px weight 500. The `dd` is in `text-2`. Each row is ruled with a hairline and laid out `5fr 7fr` from 48rem.

### Cards / Containers
- **Education card:** `bg-3`, 1px `line` border, 4px radius, 32px padding, no shadow. Its title is in gold `title`. An inner hairline separates the degree line.
- **Callout (blockquote):** `bg-2`, 1px `line` border, 8px radius, padding 16px 20px.

### Contact Band
- Full-bleed `band` with `on-band` ink, centred, with a 24px stack gap and 64px block padding. It appears on every page. The email is the headline-sized link. LinkedIn and GitHub are weight 500 links with the out-arrow mask, and hover adds an underline. The focus ring switches to `on-band`.

### Links
- The colour is `accent`, with a 1px underline at 40% `currentColor` and offset .22em. On hover the underline goes solid. Links leaving the site get the out-arrow mask at .7em and 70% opacity.

### Tables (inner pages)
- Rows are ruled with hairlines and padded 14px 24px 14px 0. Heads use the mono `label` in `muted`, and cells are in `text-2`. Numerals are tabular, and the first-column link is weight 500.

## Do's and Don'ts

### Do:
- **Do** keep page content as Markdown inside HTML wrappers. Every page also ships as `.md` and `.txt`.
- **Do** draw new icons as stroked 24×24 SVG data URIs in a `--i-*` custom property, painted through `mask` with `currentColor`.
- **Do** separate sections with a single `line` hairline and list items with ruled rows.
- **Do** use gold for the one or two things per region that are the point: a name, a title, the primary action.
- **Do** check every new text pair at 4.5:1 or better in both dark and light.
- **Do** put any new motion under `prefers-reduced-motion: no-preference` and use `var(--ease)`.
- **Do** keep cover art text-free, schematic and captioned as illustration.

### Don't:
- **Don't** use inline `<svg>`, `<script>`, `<button>` or `style=""` in pages or templates. ssg strips them, and only `skeleton.html` is trusted.
- **Don't** add JavaScript.
- **Don't** put a mono label above a heading as an eyebrow or kicker.
- **Don't** use icon fonts or glyph characters as icons.
- **Don't** add shadows to anything but covers.
- **Don't** theme the covers or the contact band to the light palette.
- **Don't** load fonts from a CDN. Both faces are self-hosted and declared in `skeleton.html`.
- **Don't** present covers as data, screenshots or photographs.
- **Don't** fabricate quotes, endorsements, testimonials or metrics.
