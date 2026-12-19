---
description: "HELIOS-ECHO: a physics-guided model that looks for exoplanets in the radio echoes of stellar flares, tested once on simulated star systems. The pre-registered answer was no, and a from-scratch rerun matched every recorded value exactly."
series_title: "Projects"
post_title: "HELIOS-ECHO"
photo: "/assets/photos/helios-echo-cme.webp"
photo_alt: "A long solar filament erupting from the Sun's edge as a coronal mass ejection, imaged by NASA's Solar Dynamics Observatory"
photo_caption: 'A filament erupting as a coronal mass ejection on 31 August 2012, seen by NASA''s SDO at 304 and 171 Å. A real CME, not HELIOS-ECHO data: Milestone 1 is simulated. Photo: <a href="https://commons.wikimedia.org/wiki/File:Magnificent_CME_Erupts_on_the_Sun_-_August_31.jpg">“Magnificent CME Erupts on the Sun - August 31”</a> by NASA Goddard Space Flight Center, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>, cropped.'
---
{{extend "pages/post"}}

*Physics-guided machine learning, simulated radio data* · Personal research project · Python and PyTorch · Nov – Dec 2026

## The question

When a star flares, it can launch a coronal mass ejection (CME). If the CME hits a planet with a magnetic field, the planet can answer with a burst of low-frequency radio emission: an echo, delayed by the planet's orbital distance and the CME's speed. HELIOS-ECHO asks whether a model can find those echoes and tell which stars host planets. No confirmed echoes from other stars exist yet, so Milestone 1 works on simulated data only.

## Method

- A **simulator** of complete star systems: M dwarfs and Sun-like stars with zero to two planets, flares and CMEs with hit tests against each planet, and a 12-channel radio instrument (1–300 MHz) with noise, gaps, interference and stellar bursts that look like echoes
- **PD-CEA** (Parker-Delayed Cross-Band Echo Attention): each flare attends over the radio data with a learned bias from a physical delay prior
- **Star-level stacking**: the evidence from every flare of a star, combined into a log Bayes factor and a calibrated planet probability
- Baselines to beat: template cross-correlation, logistic regression and gradient-boosted trees on hand-built features, and a small CNN, plus ablations of each physics part

## Evaluation

- Five exit criteria, fixed before any test data existed: planet systems found at 1% false alarms against the strongest baseline, the false-alarm rate, calibration, distance intervals and 13 robustness checks
- Every model choice frozen on validation data; the test data opened **once**, by a guarded command that refuses a second look
- A from-scratch rerun that has to match the recorded metrics

## Result

**The answer is no.** On 2,000 unseen out-of-distribution systems, the physics-guided model found planet systems no better than the strongest baseline (difference 0.000, 95% interval −0.014 to 0.019). Every model was close to chance: star-level ROC AUC 0.52–0.62 on the in-distribution test split, where 0.5 is chance. The false-alarm rate held at 0.9%; calibration and 3 of 13 robustness checks failed, and no detection had a distance that could be checked. A dry run on validation data had predicted every verdict.

The rerun retrained all **12 networks** and matched all **37,772 recorded values** exactly. The likely limit is the task, not the signal: even echoes more than ten times stronger than the noise were missed 97% of the time, and long, overlapping windows mean a model has to tell which flare caused an echo, which no model can do from one window. Under-training isn't ruled out either: most networks were still improving when training stopped at six epochs. So my first recommendations for the next milestone are to fix the task and to train until the validation loss stops falling.
