---
description: "CeresAstro: statistical detection of solar X-ray bursts in Chandrayaan-2 XSM light curves, with a precision/recall evaluation."
series_title: "Projects"
post_title: "CeresAstro"
photo: "/assets/photos/sun-sdo-131.webp"
photo_alt: "A solar flare imaged by NASA's Solar Dynamics Observatory in the 131 ångström channel"
photo_caption: 'An X3.2 flare on 14 May 2013, seen by NASA''s SDO at 131 Å. Not XSM data. Photo: <a href="https://commons.wikimedia.org/wiki/File:X3.2_Solar_flare_on_2013-05-14_at_four_wavelengths.jpg">NASA/SDO</a>, public domain, cropped.'
---
{{extend "pages/post"}}

*Statistical signal detection, Chandrayaan-2 data* · Inter-IIT Tech Meet internal selection (a past Inter-IIT problem) · Sep – Oct 2026

## Method

I chose the statistical approach for detecting solar X-ray bursts in **Chandrayaan-2 XSM** light curves, based on published flare studies:

- a **rolling-percentile** baseline
- a robust **MAD** (median absolute deviation) noise scale
- **Gaussian–exponential** pulse fits for burst shapes

## Evaluation

- One-to-one matching of detections to reference events
- **Precision, recall, F1**, and false alarms per observed hour
- A written analysis of the method's limits

## Result

At fixed settings, the tool flags **36 candidate burst windows** across **~100 observed hours**. It runs as a local web app.
