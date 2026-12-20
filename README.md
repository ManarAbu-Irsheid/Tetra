<div align="center">

<img src="assets/banner.svg" alt="Same event, different words" width="900">

# 📰 Arabic News Coverage Comparison & Bias Detection

**An NLP system that matches news stories about the same event across different Arabic news sources,<br>then compares how each source covers it: the wording used, the facts left out, and the tone, and estimates each source's bias.**

![Status](https://img.shields.io/badge/status-in%20progress-orange)
![Python](https://img.shields.io/badge/python-3.x-blue)
![NLP](https://img.shields.io/badge/NLP-Arabic-green)
![Team](https://img.shields.io/badge/team-Tetra-purple)

</div>

---

## 📌 Overview

News outlets often cover the same event very differently. This project aims to make those differences visible by:

1. **Finding** articles from different sources that report the same story.
2. **Comparing** each pair of articles in detail.
3. **Detecting** bias in each source and visualizing it.

<p align="center">
  <img src="assets/pipeline.svg" alt="Project pipeline" width="850">
</p>

---

## 👥 Team

| Member | Role |
|---|---|
| Manar Abu-Irsheid | Data collection & preprocessing |
| Alaa Badawi | Story matching |
| Sadeel Aladamat | Bias detection model |
| Balqees Rwias | Comparison & visualization |

---

## 📂 Data Sources

| Source | Details |
|--------|---------|
| **SaudiNewsNet** | 30,050 articles from 14 Saudi newspapers (21 Jul to 11 Aug 2015). Used for development and experimentation. Dates are crawl dates, reliable for about 51%. |
| **RSS feeds** | 5 sources (BBC Arabic, Al Jazeera, Asharq Al-Awsat, Okaz, Sky News Arabia), collected between 8 and 20 Nov 2026 (about 774 articles), real publication dates. Used for real-world results and the demo. |
| **Arabic Billion Words** | Postponed. Not collected yet. |

> The datasets are stored in private Kaggle Datasets (`news-bias-data` and `news-bias-rss`), not in this repository.  
> **Code:** `src/clean_ar.py`, `src/load_snn.py`, `src/rss_collect.py`.

---

## 🔗 Story Matching

Two articles are considered the same story only if **all three** conditions hold:

| | Condition | Meaning |
|---|---|---|
| 🧠 | **Semantic similarity** | The articles have a similar meaning |
| 📅 | **Date proximity** | Published within one to two days of each other |
| 🏷️ | **Shared named entities** | They mention common people or places |

> ⚠️ Similarity alone is not enough to match two articles.

---

## ⚖️ Bias Detection

- **Training:** BABE dataset, using a multilingual model.
- **Evaluation:** 300 Arabic sentences, manually labeled by the team.
- **Comparison:** a baseline model vs. AraBERT.

---

## 📊 Outputs

- **Bias heatmap:** the bias level of each news source.
- **Pairwise comparison report** for every matched pair of articles:
  - Differences in wording
  - Information omitted by each source
  - Tone of each source

---

## 🛣️ Roadmap

- [x] Start collecting RSS data
- [x] Prepare SaudiNewsNet (Arabic Billion Words sample postponed)
- [x] Build the story matching pipeline (similarity + date + entities)
- [ ] Label 300 Arabic sentences for evaluation
- [ ] Train the baseline model and AraBERT on BABE
- [ ] Build the pairwise comparison module
- [ ] Generate the bias heatmap
- [ ] Evaluate and document results

---

<div align="center">
<sub>NLP Course Project · Team Tetra</sub>
</div>
