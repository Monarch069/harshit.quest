---
description: "Stillpost: end-to-end encrypted letters with a Rust protocol core and a relay that can never read them. Harshit Joshi worked on security review and testing."
series_title: "Projects"
post_title: "Stillpost"
photo: "/assets/photos/stillpost-site.webp"
photo_alt: "The Stillpost landing page at stillpost.dev"
photo_caption: 'Stillpost''s site at <a href="https://stillpost.dev">stillpost.dev</a>. Screenshot, December 2026.'
---
{{extend "pages/post"}}

*End-to-end encrypted messaging* · Open source, Apache-2.0 and AGPL-3.0 · Security review and testing · Dec 2026

## What it is

Stillpost is a messaging system built like a postal service. You write a letter, your device seals it to the recipient's key, and a relay holds the sealed envelope until they collect it. The relay only ever sees ciphertext. The project describes it as post-quantum end-to-end encryption, with no phone numbers and no accounts but a key.

## How it's built

- **Protocol:** SPT/1, written up as a normative specification and implemented in **Rust**. The core seals and opens letters, verifies device manifests and derives safety codes, and is held to shared conformance vectors.
- **Relay:** a **Go** server that holds sealed letters until their recipients collect them, and can never read them.
- **Clients:** a web client (Svelte, with the Rust core compiled to WebAssembly), native clients for macOS, Windows, Linux, Android and iOS, and a terminal client.

## My part

Security review and testing.

## Links

- Source: [github.com/stillpost](https://github.com/stillpost) ([protocol](https://github.com/stillpost/protocol), [relay](https://github.com/stillpost/relay), [web client](https://github.com/stillpost/client-web))
- Live: [stillpost.dev](https://stillpost.dev) · Web client: [web.stillpost.dev](https://web.stillpost.dev)
