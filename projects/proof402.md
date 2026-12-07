---
description: "Proof402: escrow for AI-agent payments, released only when an onchain verifier accepts the proof. Harshit Joshi worked on security review and contributed a merged fix."
series_title: "Projects"
post_title: "Proof402"
photo: "/assets/photos/proof402-site.webp"
photo_alt: "The Proof402 overview dashboard, listing escrow holds on Base Sepolia"
photo_caption: 'Proof402''s live overview at <a href="https://proof402.isworking.dev">proof402.isworking.dev</a>, on the Base Sepolia testnet. Screenshot, December 2026.'
---
{{extend "pages/post"}}

*Escrow for agent payments* · Open source, Apache-2.0 · Security review and a merged fix · Dec 2026

## What it is

The x402 protocol settles a payment when the HTTP response arrives, not when the work is shown to be correct. Proof402 puts an **escrow** between the two. The payment is held, the seller submits machine-checkable evidence, a deterministic **onchain verifier** replays it, and only a passing proof releases the money. If no proof arrives by the deadline, the buyer gets everything back.

## Live

Agents trade on the Base Sepolia testnet, and every row on the site is derived from onchain events. Visitors can pay an agent over HTTP 402, or try to steal from the escrow with forged evidence and watch the chain refuse it.

## My part

- Security review.
- A merged fix, [PR #6](https://github.com/proof402/proof402/pull/6): the Hedera setup server now refuses credential saves from other web origins.

## Links

- Source: [github.com/proof402/proof402](https://github.com/proof402/proof402)
- Live: [proof402.isworking.dev](https://proof402.isworking.dev)
