
<div align="center">

<img src="assets/banner.svg" alt="Same event, different words" width="900">

# 📰 Arabic News Coverage Comparison & Bias Detection

**An NLP system that matches news stories about the same event across different Arabic news sources,<br>then compares how each source covers it: the wording used, the facts left out, and the tone, and estimates each source's bias.**

![Status](https://img.shields.io/badge/status-completed-brightgreen)
![Python](https://img.shields.io/badge/python-3.x-blue)
![NLP](https://img.shields.io/badge/NLP-Arabic-green)
![Team](https://img.shields.io/badge/team-Tetra-purple)

</div>

---

## 📌 Overview

News outlets often cover the same event very differently. This project provides an Arabic Natural Language Processing (NLP) system that makes these differences visible by:

1. **Finding** articles from different sources that report the same story.
2. **Comparing** matched pairs of articles in detail.
3. **Detecting** potential media bias and visualizing differences across news sources.

The project has been successfully completed and submitted as part of the NLP course.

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
| **RSS feeds** | 5 sources (BBC Arabic, Al Jazeera, Asharq Al-Awsat, Okaz, Sky News Arabia), collected between 8 and 20 Nov 2026 (about 774 articles), with real publication dates. Used for real-world analysis and the final demo. |
| **Arabic Billion Words** | Considered during the planning phase but excluded from the final project scope. |

> The datasets are stored in private Kaggle Datasets (`news-bias-data` and `news-bias-rss`), not in this repository.
>
> **Code:** `src/clean_ar.py`, `src/load_snn.py`, `src/rss_collect.py`.

---

## 🔗 Story Matching

Two articles are considered to cover the same story only if **all three** conditions hold:

| | Condition | Meaning |
|---|---|---|
| 🧠 | **Semantic similarity** | The articles have a similar meaning |
| 📅 | **Date proximity** | Published within one to two days of each other |
| 🏷️ | **Shared named entities** | They mention common people or places |

> ⚠️ Similarity alone is not enough to match two articles.

---

## ⚖️ Bias Detection

The bias detection component estimates potential bias in news coverage using NLP models.

- **Training:** BABE dataset, using a multilingual model.
- **Evaluation:** 300 Arabic sentences, manually labeled by the team.
- **Model comparison:** A baseline model vs. AraBERT.

---

## 📊 Project Outputs

The completed system provides:

- **Bias heatmap:** Visualization of the estimated bias level across news sources.
- **Pairwise comparison reports** for matched pairs of articles:
  - Differences in wording.
  - Information omitted by each source.
  - Tone of each source.
- **Story matching results:** Identification of articles covering the same event across different Arabic news outlets.
- **Model evaluation:** Comparison of bias detection model performance.

---

## 🛣️ Project Milestones

- [x] Collect RSS data
- [x] Prepare and preprocess SaudiNewsNet
- [x] Build the story matching pipeline (similarity + date + entities)
- [x] Label 300 Arabic sentences for evaluation
- [x] Train the baseline model and AraBERT on BABE
- [x] Build the pairwise comparison module
- [x] Generate the bias heatmap
- [x] Evaluate and document results
- [x] Complete and submit the final project

---

## 🎯 Project Status

**Completed & Submitted ✅**

All core project components have been implemented, integrated, evaluated, and documented.

This project demonstrates the application of Arabic NLP techniques to news coverage comparison and automated media bias detection.

---

<div align="center">

**Developed by Team Tetra 💜**

<sub>NLP Course Project · 2026</sub>

</div>

