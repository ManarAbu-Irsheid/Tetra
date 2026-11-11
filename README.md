# Arabic News Coverage Comparison & Bias Detection 📰

An NLP system that matches news stories about the same event across different Arabic news sources, then compares how each source covers it: the wording used, the facts left out, and the tone, and estimates each source's bias.

> **Status:** 🚧 In progress. Data collection is done; matching and bias models are in development.

## Team

- Manar Abu-Irsheid
- Alaa Badawi
- Sadeel Aladamat
- Balqees Rwias

## Overview

News outlets often cover the same event very differently. This project aims to make those differences visible by:

1. Finding articles from different sources that report the same story.
2. Comparing each pair of articles in detail.
3. Detecting bias in each source and visualizing it.

## Data Sources

| Source | Details |
|--------|---------|
| **SaudiNewsNet** | 30,050 articles from 14 Saudi newspapers, 21 Jul to 11 Aug 2015 (dates are crawl dates; reliable for about 51%) |
| **RSS feeds** | 5 sources (BBC Arabic, Al Jazeera, Asharq Al-Awsat, Okaz, Sky News Arabia), collected daily, real publication dates |
| **Arabic Billion Words** | A small sample from two newspapers over a shared time period (optional, not collected yet) |

The datasets are stored in private Kaggle Datasets, not in this repository.
Code: `src/clean_ar.py` (text cleaning), `src/load_snn.py`, `src/rss_collect.py`.

## Story Matching

Two articles are considered the same story only if **all three** conditions hold:

1. **Semantic similarity:** the articles have a similar meaning.
2. **Date proximity:** published within one to two days of each other.
3. **Shared named entities:** they mention common people or places.

Similarity alone is not enough to match two articles.

## Bias Detection

- **Training:** BABE dataset, using a multilingual model.
- **Evaluation:** 300 Arabic sentences, manually labeled by the team.
- **Comparison:** a baseline model vs. AraBERT.

## Outputs

- **Bias heatmap:** the bias level of each news source.
- **Pairwise comparison report** for every matched pair of articles:
  - Differences in wording
  - Information omitted by each source
  - Tone of each source

## Roadmap

- [ ] Start collecting RSS data
- [ ] Prepare SaudiNewsNet and Arabic Billion Words samples
- [ ] Build the story matching pipeline (similarity + date + entities)
- [ ] Label 300 Arabic sentences for evaluation
- [ ] Train the baseline model and AraBERT on BABE
- [ ] Build the pairwise comparison module
- [ ] Generate the bias heatmap
- [ ] Evaluate and document results
