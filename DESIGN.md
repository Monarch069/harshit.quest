---
name: harshit.quest
description: A railway station named Harshit Joshi. Yellow name board, printed timetable, destination posters, enquiry ticket. Light only.
colors:
  paper: "#f2f2ef"
  ink: "#141414"
  muted: "#4a4843"
  sign: "#ffd100"
  platform: "#d9d6ce"
  red: "#c21d17"
  on-red: "#ffffff"
typography:
  display:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(52px, 2rem + 6.4vw, 132px)"
    fontWeight: 800
    lineHeight: 0.92
    letterSpacing: "-0.02em"
    fontVariation: "'wdth' 112"
  headline:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(34px, 1.6rem + 2.4vw, 56px)"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "-0.015em"
    fontVariation: "'wdth' 112"
  devanagari:
    fontFamily: "Mukta, Archivo, sans-serif"
    fontSize: "clamp(34px, 1.6rem + 2.4vw, 56px)"
    fontWeight: 700
    lineHeight: 1.15
  title:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(21px, 1.3rem + .4vw, 26px)"
    fontWeight: 800
    lineHeight: 1.15
    fontVariation: "'wdth' 108"
  lead:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(21px, 1.3rem + .4vw, 26px)"
    fontWeight: 500
    lineHeight: 1.3
  body:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.55
    fontFeature: "tnum"
  label:
    fontFamily: "Archivo, Mukta, ui-sans-serif, system-ui, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.45
rounded:
  none: "0px"
spacing:
  margin: "clamp(16px, 3vw, 40px)"
  section: "clamp(80px, 10vw, 150px)"
  bar: "60px"
  bar-narrow: "108px"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.sign}"
    rounded: "{rounded.none}"
    padding: "14px 26px"
  button-primary-hover:
    backgroundColor: "{colors.muted}"
    textColor: "{colors.sign}"
  header-bar:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    padding: "6px clamp(16px, 3vw, 40px)"
  name-board:
    backgroundColor: "{colors.sign}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    rounded: "{rounded.none}"
    padding: "clamp(30px, 3.8vw, 60px) clamp(30px, 4vw, 64px)"
  live-strip:
    backgroundColor: "{colors.red}"
    textColor: "{colors.on-red}"
    typography: "{typography.label}"
    padding: "10px 16px"
  timetable-sheet:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "clamp(36px, 5vw, 72px) clamp(20px, 5vw, 64px)"
    width: "1000px"
  poster-strip-sign:
    backgroundColor: "{colors.sign}"
    textColor: "{colors.ink}"
    padding: "18px 16px"
  poster-strip-ink:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    padding: "18px 16px"
  poster-strip-platform:
    backgroundColor: "{colors.platform}"
    textColor: "{colors.ink}"
    padding: "18px 16px"
  letter:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    padding: "clamp(40px, 6vw, 72px) clamp(24px, 5vw, 64px)"
    width: "680px"
  enquiry-ticket:
    backgroundColor: "{colors.sign}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "clamp(36px, 5vw, 64px) clamp(20px, 5vw, 64px)"
    width: "1000px"
  quote-block:
    backgroundColor: "{colors.platform}"
    textColor: "{colors.ink}"
    padding: "20px 24px"
---

# Design System: harshit.quest

## Overview

**Creative North Star: "The Station"**

The site is a railway station named Harshit Joshi. The visitor steps off at a yellow Indian Railways name board, reads a printed timetable on the platform, passes destination posters, picks up a letter, and ends at the enquiry counter's ticket. Every section is one piece of a station's printed and painted material, built as a filled shape with real edges on a light ground. Nothing is a generic card.

The world is light only. The ground is timetable paper and the text is black ink. Concrete fields set the printed sheets apart. Sign yellow is the one loud colour, and it marks the things a station paints: the name board, the posters and the ticket. Railway red appears on exactly one element, the live strip. Type is one variable grotesque, Archivo, pushed wide and heavy for signage and kept plain for reading. Devanagari in Mukta stands above the Latin name, as it does on the real boards. The photographs are real places from open collections, credited on the page, and captioned for what they actually show.

The user rejected the previous dark charcoal and gold build, and named its "dark + gold colours" and its "template / AI look". Neither returns in any form.

**Key Characteristics:**
- Light only: paper ground, ink text, no dark theme and no dark sections other than one ink poster strip.
- Sign yellow carries the identity. Red marks the live strip and nothing else.
- Signage is uppercase, wide (112%) and heavy (800). Reading text is sentence case at 18px.
- Square corners, no shadows, no gradients. Depth comes from paper laid on concrete or photographs.
- Real photographs only, credited, with honest captions.
- Scroll-driven motion that degrades to a static, complete page.

## Colors

A two-colour print job (ink and sign yellow) on paper and concrete, with one red signal.

### Primary
- **Name-board Yellow** (sign): the station name board, the inner-page title boards, the first destination poster strip, the enquiry ticket, the ink button's lettering, text selection and the browser theme colour. Ink sits on it at 12.6:1.

### Secondary
- **Railway Red** (red): only the live strip ("Open to internships · Jammu <time>"), with white text at 6.0:1. A computed-style sweep of the build finds it on exactly one element per page.
- **Strip White** (on-red): text on the red strip only. It is not a surface and not a substitute for paper.

### Neutral
- **Timetable Paper** (paper): the page ground, the header bar, the timetable sheet, the letter, the ink poster strip's lettering and the ticket's perforation dots.
- **Station Ink** (ink): all text, the board's inset frame, the timetable head rule, the button fill, the focus ring and the second poster strip. It reads at 16.4:1 on paper and 12.7:1 on platform.
- **Worn Ink** (muted): secondary text such as standfirsts, table heads, captions and photo credits, at 8.1:1 on paper and 6.3:1 on platform. It is also the button hover fill, where sign yellow reads on it at 6.25:1.
- **Platform Concrete** (platform): the field under the timetable sheet, the third poster strip, blockquotes, inline code and the 1px row rules in tables.

### Named Rules
**The One Signal Rule.** Red marks the live strip and nothing else: no red hovers, links, headings or icons. If a second red element appears, one of them is wrong.

**The No Red On Yellow Rule.** Red text on sign yellow reads at only 4.13:1. Never set red on yellow, and never put the live strip on a yellow board.

**The Daylight Rule.** There is no dark ground and no dark theme. Ink is a colour for text, frames, buttons and one poster strip, never a page or section background.

## Typography

**Display Font:** Archivo variable (wdth 62–125, wght 100–900), self-hosted, with ui-sans-serif and system-ui as fallbacks
**Devanagari Font:** Mukta 700, a Devanagari-only subset (unicode-range U+0900–097F)
**Label/Mono Font:** none. Monospace (ui-monospace, Menlo) appears only on real inline code.

**Character:** A blunt, wide grotesque that behaves like painted station lettering at signage scale and like a plain printed timetable at reading scale. Mukta gives the Hindi name the same weight and presence as the Latin.

### Hierarchy
- **Display** (800, wdth 112, --t5 clamp 52–132px, line-height 0.92, -0.02em, uppercase): the name on the home board only. The h1 is min-content wide, one word per line, so the board hugs its lettering.
- **Headline** (800, wdth 112, --t4 clamp 34–56px, line-height 1, -0.015em): section heads in sentence case ("Projects", "Destinations", "About") and inner-page board titles; inner-page h2s keep this face and stretch at --t3. Uppercase applies only on signage: the board titles, the poster destinations (-0.01em) and the ticket's "Enquiry".
- **Devanagari** (Mukta 700, --t4, line-height 1.15): हर्षित जोशी above the board name and पूछताछ on the ticket. Nowhere else.
- **Title** (800, wdth 108, --t3 clamp 21–26px, line-height 1.15): timetable service names, the letter signature and the ticket email.
- **Lead** (500, --t3, line-height 1.3): the board sentence (34ch max) and the ticket line (30ch max).
- **Body** (400, --t2 18px, line-height 1.55, tabular numerals site-wide): paragraphs, capped at 68ch on inner pages and 52ch for standfirsts.
- **Label** (600–700, --t1 14px, sentence case): table heads, the "via <project>" line, the live strip, captions and credits. Labels are never letterspaced and never uppercase.

### Named Rules
**The Five Sizes Rule.** Every text size is one of --t1 to --t5. A new size means a new role, and there isn't one.

**The Signage Case Rule.** Uppercase belongs to painted signage: the board titles, the poster destinations and the ticket heading. Everything else is sentence case.

## Layout

Full-bleed sections stack vertically with a single side margin (--m, clamp 16–40px) and a section rhythm of --gap (clamp 80–150px). Printed pieces sit centred on their field. The timetable sheet and the ticket cap at 1000px and the letter at 680px.

- **Header bar:** a 60px bar on paper, with the wordmark left and three links right. Below 26.5rem it wraps to two rows and --bar becomes 108px.
- **Hero:** a full-bleed photograph fills the first screen under the bar (100svh minus --bar). The name board is anchored bottom-left, at most 1120px wide, and the live strip sits top-right (top-left below 48rem). With motion, the hero holds for 150svh (130svh below 48rem) so the board can dock. Without motion, the hero is exactly one screen.
- **Timetable:** the sheet on a platform field. Below 40rem the table head is visually hidden and each row stacks as a block.
- **Destinations:** three equal columns with a 12px gap, collapsing to one column with a 28px gap below 48rem.
- **Letter:** the paper sheet centred over a full-bleed photograph.
- **Inner pages:** crumb, then a full-width title board, then text at 68ch. At 72rem and up the project photo moves to a sticky right column (4:5, 520px max, 24px from the top). Below that it sits inline at 4:3.

Breakpoints are 26.5rem (bar wraps), 40rem (timetable rows stack), 48rem (phone composition) and 72rem (inner-page photo column).

## Elevation & Depth

The system is flat and uses no shadows. Depth is material: paper laid on platform concrete, a yellow board and a paper letter laid over photographs, and a ticket cut out of the ground. The only gradient in the build is the ticket's alpha mask, which cuts the notches; it is never a visible gradient, and it is removed below 48rem.

### Named Rules
**The Laid-On Rule.** A surface reads as raised only because it is a filled panel on a contrasting field or photograph. Never use box-shadow, glow, blur or translucent glass.

## Shapes

Every corner is square (0px). Edges come from the station's own materials:
- **Board frame:** a black frame painted inside the name board, drawn as an ink outline (3–6px) with a negative offset (10–18px).
- **Timetable head rule:** a 6px ink bar above the sheet's heading. The sheet is straight-cut, with no scallops.
- **Table rules:** a 3px ink rule under the head row and 1px platform rules between rows.
- **Ticket:** two semicircular 16px notches where a 6px dotted paper perforation crosses the ticket. On phones the ticket stands upright and the perforation runs across.
- **Photographs:** 4:5 posters, 4:3 inline on narrow inner pages, and full-bleed fields.

These are the only lines in the system, apart from the focus ring and link underlines.

## Components

### Buttons
Solid and blunt, like a stamped counter sign.
- **Shape:** square (0px).
- **Primary:** an ink fill with sign-yellow lettering, 700 weight, 14px 26px padding. It appears as "Email me" on the board and "Write to me" on the ticket.
- **Hover / Focus:** hover changes the fill to worn ink over 160ms ease-out, and the lettering stays yellow. Active nudges the button down 1px. Focus is the global 3px ink outline at a 3px offset.
- **Secondary:** a plain underlined 700 link beside the primary ("See projects"). The underline is 0.08em and thickens to 0.14em on hover.

### Navigation
- **Header bar:** the wordmark at 800, wdth 118, with three links at 500 and no underline at rest. On hover they gain a 0.14em underline, with 10px block padding for the touch target. No sticky header and no hamburger menu: below 26.5rem the bar wraps.
- **Crumb:** one underlined 700 link above the inner-page board.

### Name Board (signature)
A sign-yellow panel with the inset black frame. It is fit-content and holds the Devanagari name, the display name, the lead sentence and the actions. With motion, it is pinned while the hero holds and docks to 0.6 scale from its bottom-left corner over the first 55svh of scroll. On inner pages the same board spans the full width with a headline-size title.

### Live Strip
A red block with white 14px 600 text: "Open to internships · Jammu <time>". The time is filled by the only script on the site, and without script it reads "IST". It never pulses and carries no dot.

### Printed Timetable
A real Markdown table (Service / Route / Runs) on a paper sheet over platform concrete. The sheet has the 6px head rule, title-size service names that link to project pages, and "Runs" dates that never wrap. With motion, the rows flap down into place (rotateX from -70°).

The sheet holds groups, each under an h3 at title size (Archivo 800, 108%) with its own table: "Coursework and Inter-IIT" (Service / Route: method → result / Runs) and "Open source" (Project / What it is / My part / When). In the open-source group, the My part column is set at 600 weight so the role stays legible. Each open-source project also has a page of its own, whose picture is a screenshot of the project's live site.

### Destination Posters
A 4:5 photograph above a label strip. The strip holds the destination at headline size in uppercase, then "via <project>" at 14px 700, then the caption at 14px. The three strips cycle sign/ink, ink/paper and platform/ink, assigned by position because the sanitiser strips inline styles. With motion, each tile lifts and its image settles from 1.1 scale.

### Letter
A paper sheet over a full-bleed photograph of the campus, signed with the name at title size. With motion, the sheet and its paragraphs rise into place.

### Enquiry Ticket
On every page. A sign-yellow ticket, split 1.1:1 into the main part (the uppercase "Enquiry" heading, पूछताछ and the lead line) and the stub (the email address at title size, the profile links, the Jammu time and the primary button). The perforation and notches are described in Shapes. With motion, the stub tears slightly away (18px across and 1.5°) as the ticket enters view.

### Content Blocks
Blockquotes and inline code sit on platform concrete. Inner-page tables reuse the timetable rules. List markers are ink.

## Do's and Don'ts

### Do:
- **Do** build each new section as another piece of station material (a sign, a sheet, a poster, a ticket) laid on paper, concrete or a photograph.
- **Do** keep every text pair at AA or better. The measured pairs are ink on paper 16.4, ink on sign 12.6, muted on paper 8.1, sign on muted 6.25 and white on red 6.0.
- **Do** use the five type sizes (--t1 to --t5) and Archivo's width axis: 108 for titles, 112 for headlines and signage, 118 for the wordmark.
- **Do** use real, credited photographs, credit them on the page, embed their provenance, and caption each for what it actually shows rather than as the project's own data.
- **Do** put motion inside prefers-reduced-motion: no-preference and @supports (animation-timeline), and drive it from scroll, so the page without motion is complete and exactly one screen tall in the hero.
- **Do** keep content as Markdown inside thin HTML wrappers, so the .md and .txt variants stay readable.
- **Do** keep the ticket at the end of every page.

### Don't:
- **Don't** reintroduce a dark ground, a dark theme, gold or any dark-and-gold pairing. The user rejected them.
- **Don't** use red anywhere but the live strip, and never set red text on yellow (4.13:1).
- **Don't** use gradients, apart from the ticket's alpha notch mask, or shadows of any kind.
- **Don't** draw lines other than the board frame, the timetable head rule, the table rules and the perforation (the focus ring and link underlines excepted).
- **Don't** add eyebrows or kickers above headings, or tiny letterspaced uppercase labels.
- **Don't** round corners.
- **Don't** add an oversized footer wordmark, a pulsing status dot or decorative icons.
- **Don't** use monospace for anything but real code.
- **Don't** put svg, script, button or inline styles in pages or templates. The sanitiser strips them, and only skeleton.html is trusted.
- **Don't** add JavaScript beyond the Jammu clock.
