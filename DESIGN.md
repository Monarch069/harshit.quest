---
name: harshit.quest
description: The site opens at dusk under the real sky over IIT Jammu and ends after dark, with the street lamps lit.
colors:
  ground: "#f7f8fb"
  ink: "#1f1a30"
  slate: "#47415b"
  mist: "#dcdae5"
  coral: "#f0906c"
  ember: "#d4623f"
  dusk: "#2c2442"
  lilac: "#cbc4da"
  on-dusk: "#ffffff"
typography:
  display:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: "min(15.5vw, 24svh, 252px)"
    fontWeight: 700
    lineHeight: 0.92
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 1.6rem + 3vw, 4.25rem)"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.015em"
  title:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.625rem, 1.4rem + .7vw, 2rem)"
    fontWeight: 700
    lineHeight: 1.25
  lead:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.125rem, 1.05rem + .5vw, 1.5625rem)"
    fontWeight: 400
    lineHeight: 1.4
  body:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.125rem, 1.05rem + .15vw, 1.1875rem)"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "National Park, ui-sans-serif, system-ui, sans-serif"
    fontSize: ".9375rem"
    fontWeight: 400
    lineHeight: 1.4
rounded:
  picture: "8px"
  pill: "24px"
  node: "50%"
spacing:
  margin: "clamp(20px, 4vw, 56px)"
  section: "clamp(88px, 11vw, 160px)"
components:
  email-pill:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.on-dusk}"
    rounded: "{rounded.pill}"
    padding: "0 20px 0 16px"
  timeline-node:
    backgroundColor: "{colors.coral}"
    textColor: "{colors.ink}"
    rounded: "{rounded.node}"
    size: "64px"
  page-head:
    backgroundColor: "{colors.dusk}"
    textColor: "{colors.on-dusk}"
    typography: "{typography.headline}"
  contact:
    backgroundColor: "{colors.dusk}"
    textColor: "{colors.lilac}"
---

# Design System: harshit.quest

## Overview

**North star: dusk over the campus.** The visitor arrives at sunset under a real photograph of the sky over IIT Jammu, reads a bright, quiet page, and reaches "Say hello" after dark, when the same street lamps have come on. The page order follows the reference the user chose (izzydoesizzy/resumetemplate): full-screen photo greeting, About, three Skills, an alternating "Things I've done" timeline, contact.

The user picked this version on 2026-12-22 over two others (Daylight, Signal). The railway-station theme it replaces, the dark + gold build before that, and anything that reads as a template are anti-references.

## Colors

All sampled from the hero photograph.

- **Ink** `#1f1a30`: the name, headings, links, drawings. Violet, not black.
- **Slate** `#47415b`: body text on the light ground.
- **Ground** `#f7f8fb`: the page. Cool white, never cream.
- **Mist** `#dcdae5`: hairlines, and the timeline before it is lit.
- **Coral** `#f0906c`: the lit cloud. Fills only: the timeline, its nodes, one accent in each Skills drawing. Never text.
- **Ember** `#d4623f`: link underlines and list markers.
- **Dusk** `#2c2442`: the ground in both skyline pictures, and every surface that continues it. If this value changes, both pictures must be made again.
- **Lilac** `#cbc4da`: body text on dusk.

**The silhouette rule.** Whatever stands against the light is dark: the name, the trees, the lamps. Whatever stands on the ground is white: the hero's status line, page titles, contact.

## Typography

One family, National Park (SIL OFL 1.1, licence beside the files), Regular and Bold, subset to Latin. Rounded strokes like routed park signs. It has no italic, so emphasis is bold. Digits that change (the clock) are tabular. Text sizes are in rem, so they follow the visitor's own text-size setting; the name, the email address and the phone menu are sized to the window, so that each fits.

## Layout

- Home is centred. Project text is left-aligned with the photo beside it at its own 4:5 from 70rem up, and above the text below that.
- Timeline: two sides and a spine; text always leans on the spine, so left-hand text is right-aligned. Below 44rem it is one column with the spine at the left.
- The hero photo is pinned to the bottom edge of its box, so every crop keeps the ground. The name sits above the lamps.
- The photo's sideways crop changes with the window's shape (`object-position` at 3:2 and 1:1) so that the moon never sits on the site name and no pole or lamp touches text. Windows under 32rem tall, such as a phone on its side, show the photo larger, which moves the moon out of frame. Check these again if the photo or the hero text changes.
- Breakpoints: 23rem (smallest phones), 44rem (phone), 64rem (tablet timeline), 70rem (project photo beside text); by shape, 3:2, 1:1 and 32rem tall (hero crop).

## Elevation & Depth

None. No shadows, no cards, no glass. Depth comes from the silhouettes.

## Shapes

8px corners on pictures, round nodes, one pill (Email) and one outlined pill (every project). Drawings use a 5px ink line with round ends.

## Components

- **Skyline** (signature): `iit-jammu-dusk.webp` (sky and silhouette) opens every page; `iit-jammu-skyline.webp` (the silhouette alone, transparent, three lamps lit) closes it over a gradient from the page ground to coral. The trees keep the photograph's own outline; the wires, posts, lamps and railing are redrawn over it so they stay sharp.
- **Timeline event** (signature): a 64px coral node with the project's own icon, and under it a burst on the line with a fast rise and slow decay, as in a light curve.
- **Skills drawings**: three line drawings standing on one horizon that runs the full width: a bell curve with a shaded tail, the EcoCell cassette, a pair of braces.
- **Page head**: skyline, then the title in white on the ground. The 404 page stays on the ground all the way down.
- **Table**: hairline rows; on phones each row becomes a short stack.

## Motion

One idea: the timeline warms from mist to coral as you read, and each node lights when the line reaches it. CSS scroll timelines only, inside `prefers-reduced-motion: no-preference` and `@supports`. Without either, it is simply all lit.

## Do's and Don'ts

**Do**
- Keep text over the sky at 4.5:1 or better, measured on the rendered pixels, not the palette.
- Keep the plain colours behind both skyline pictures readable on their own: they are what a visitor sees until the photo arrives.
- Credit the sky on every page; it is CC BY-SA 4.0, edited, so the edited version has the same licence. Credit project photos on the home page and in their captions.
- Say in the caption when a picture is not the project's own hardware or data.
- Put new icons in `assets/icons/` and hand their URLs to the stylesheet in `skeleton.html`: `style.css` is not interpolated, and pages may not contain SVG or inline styles.

**Don't**
- No dark theme, no black + gold, no cream.
- No coral text, no gradient text, no all-caps labels.
- No second typeface, no shadows, no card grids, no entrance animations.
