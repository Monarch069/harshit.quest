# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: recruiters and engineers screening Harshit for internships. They arrive from a CV, LinkedIn or GitHub link, skim on a laptop or phone, and need to see in under a minute what he has built, how he works, and how to reach him.

Secondary: professors, Inter-IIT and hackathon teammates, and peers checking his projects.

## Product Purpose

Personal site for Harshit Joshi, first-year B.Tech Mathematics and Computing student at IIT Jammu (Aug 2026 – May 2030). Success is a visitor opening a project page or emailing harshit@harshit.quest.

## Positioning

Method over hype: each project is described by the method chosen and how it was evaluated (statistical detection with precision/recall, causal time-series features, a costed hardware prototype), not by buzzwords.

## Capabilities and Constraints

- Built with isworking/ssg (Markdown pages, `templates/`, trusted `skeleton.html`), deployed to Cloudflare Workers at harshit.quest.
- Every page also ships as `.md` and `.txt` variants chosen by the Accept header; content must stay readable in Markdown.
- Raw HTML in pages and templates is allow-listed: no `<script>`, `<svg>`, `<button>` or `style=""`. Only the skeleton is unfiltered.
- The site currently runs no JavaScript.
- The content folder also holds private notes that must never be published.

## Brand Commitments

- The visual design follows the user-supplied Stitch design (`stitch_website_design_showcase.zip`).
- A light variant that follows the visitor's system setting must remain.
- Header status: "Open to internships".

## Evidence on Hand

- Three projects with real figures: EcoCell (59-item BOM within INR 14,302), Sera (~9.3M sequences, XGBoost), CeresAstro (36 candidate burst windows across ~100 observed hours).
- Contact: harshit@harshit.quest, LinkedIn monarch069, GitHub Monarch069.
- No portrait photo, project photos or testimonials exist. Never fabricate quotes, endorsements or metrics; project covers are schematic illustrations and must not read as measured data.

## Product Principles

1. Show the method, not adjectives.
2. Every claim traces to a project page.
3. Fast and light: no JavaScript unless it earns its place.
4. Readable by people and by agents (Markdown variants stay clean).
