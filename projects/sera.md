---
description: "Sera: causal Hold/Long/Short prediction on second-level market data with Kalman, CUSUM and time-encoding features and an XGBoost classifier."
series_title: "Projects"
post_title: "Sera"
photo: "/assets/photos/bombay-stock-exchange.webp"
photo_alt: "The Bombay Stock Exchange building on Dalal Street, Mumbai"
photo_caption: 'The Bombay Stock Exchange, Mumbai. Sera worked on anonymised second-level data, not BSE data. Photo: <a href="https://commons.wikimedia.org/w/index.php?curid=168270506">Jishnu12684</a>, CC0, cropped.'
---
{{extend "pages/post"}}

*Time-series machine learning for trading* · Inter-IIT Tech Meet internal selection (a past Inter-IIT problem) · Sep – Oct 2026

## Framing

I framed the brief as a **causal three-class prediction problem** (Hold / Long / Short) on second-level data for two anonymized instruments with masked features. Each decision uses only past information.

## Features

I researched and proposed these engineered features:

- a **Kalman-filter** smoothed-price slope
- a **CUSUM-style** regime state
- **sine/cosine encoding** of trading time

## Pipeline

The pipeline trains an **XGBoost** classifier in memory-bounded batches over **~9.3M sequences**. A cost-aware backtester scores the results.
