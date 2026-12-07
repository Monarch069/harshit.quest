---
description: "Knock: prove you're human with one press on a Wedgie, checked against World ID and an ENS name. Open source (MIT), built by Harshit Joshi with Rajdeep Malakar."
series_title: "Projects"
post_title: "Knock"
photo: "/assets/photos/knock-site.webp"
photo_alt: "The Knock console at getknock.dev, showing the steps to set up a Wedgie"
photo_caption: 'Knock''s console at <a href="https://getknock.dev">getknock.dev</a>, setting up a Wedgie. Screenshot, December 2026.'
---
{{extend "pages/post"}}

*Human verification with a device you own* · Open source, MIT · Built with Rajdeep Malakar · Nov 2026

## What it does

Knock lets a website check that a visitor is a human with one press of a button on a device they own. A **Wedgie** (a small board with a screen and a secure chip) signs a "knock", and the site checks it against the person's **World ID** and **ENS** name. No Knock server is involved at knock time.

## How it works

- **Bind, once.** The Wedgie's key is proven to a World ID nullifier on World Chain, then named in ENS.
- **Knock.** A site opens the Door popup. The Wedgie shows the site's origin, you press green, and it returns a signed pass.
- **Verify.** The site's own verifier checks the ENS name, the binding receipt, the P-256 signature, the counter and the nullifier.
- **Kill.** A lost or stolen Wedgie's name can be unregistered from the Console with the wallet alone.

## My part

I built Knock with Rajdeep Malakar.

## Links

- Source: [github.com/getknock/knock](https://github.com/getknock/knock)
- Live: [getknock.dev](https://getknock.dev) · Docs: [docs.getknock.dev](https://docs.getknock.dev)
