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
- JavaScript is limited to one small inline script in skeleton.html, which shows the local time in Jammu. Without it the markup reads "IST".
- The content folder also holds private notes that must never be published.

## Brand Commitments

- The Stitch-based design (Dec 2026) was withdrawn by the user ("remove this ugly design"); its look is an anti-reference, not a constraint.
- The railway-station theme that followed was replaced on 2026-12-22. The user asked for a redesign based on izzydoesizzy/resumetemplate and picked "Dusk" from three versions. See DESIGN.md.
- The page is light, with one dusk-violet section at the end. The user rejected dark + gold on 2026-12-08, so there is no dark theme.
- Status line: "Open to internships", shown on the dark ground at the foot of the hero with the Jammu time.

## Evidence on Hand

- Three projects with real figures: EcoCell (59-item BOM within INR 14,302), Sera (~9.3M sequences, XGBoost), CeresAstro (36 candidate burst windows across ~100 observed hours).
- Open source, with Rajdeep Malakar (roles confirmed by the user on 2026-12-08): Knock (MIT; co-built), Stillpost (Apache-2.0/AGPL-3.0; security review and testing), Proof402 (Apache-2.0; security review plus the merged Origin-check fix, PR #6). GitHub shows Rajdeep as the main committer, so never claim more than these roles.
- Contact: harshit@harshit.quest, LinkedIn monarch069, GitHub Monarch069.
- No portrait photo, project photos or testimonials exist. Never fabricate quotes, endorsements or metrics; found photographs (open collections, credited on the page) show each project's world, and their captions must never present them as the project's own data or hardware.

## Product Principles

1. Show the method, not adjectives.
2. Every claim traces to a project page.
3. Fast and light: no JavaScript unless it earns its place.
4. Readable by people and by agents (Markdown variants stay clean).
