<div align="center">

# 🔗 Story Matching Module

**Part of _Arabic News Coverage Comparison & Bias Detection_ · Team Tetra**

**Branch:** `alaa` · **Author:** Alaa Badawi (Person 2)

</div>

---

## 🎯 Goal

Find pairs of articles from **different sources** that report the **same event**.
These pairs are the input for the bias model (Person 3) and the comparison & heatmap (Person 4).

<p align="center">
  <img src="assets/matching.svg" alt="Matching pipeline" width="850">
</p>

---

## 🗂️ Data

Both datasets were collected and preprocessed by Manar (diacritics removed, Arabic letters normalized).

| | Dataset | Articles | Sources | Period |
|---|---|---|---|---|
| **1** | SaudiNewsNet | 30,050 (used: 4,754 + 3,274) | 14 Saudi newspapers (used: Al Riyadh, Al Jazirah) | Jul–Aug 2015 |
| **2** | RSS feeds | 767 | Al Jazeera, Sky News Arabia, Okaz, Asharq Al-Awsat, BBC Arabic | Nov 2026 |

---

## 🧰 Models (pretrained, used as tools)

| Step | Model | What it does |
|---|---|---|
| Embedding | `paraphrase-multilingual-MiniLM-L12-v2` | Turns each article into a 384-number vector that represents its meaning |
| NER | `CAMeL-Lab/bert-base-arabic-camelbert-mix-ner` | Extracts names of people, places and organizations |

No model is trained in this module.

---

## ⚙️ Method

1. **Embedding:** title + first 500 characters of each article → vector.
2. **Cosine similarity:** compare every article with the articles of the other source(s).
3. **Date window:** keep only candidates published within **±2 days**.
4. **Shared entities:** the pair must share at least one name. Very frequent names (e.g. Riyadh, Trump, Iran) are ignored, since they do not identify a specific event.
5. **Decision:** similarity **≥ 0.75** + at least one shared entity → same event.

**Improvement in Dataset 2:** keep the **top 3** candidates per source instead of only the best one.
A wrong article sometimes scored higher and hid the true match (83 → 121 pairs).

---

## 📊 Results

| | Dataset 1 (SaudiNewsNet) | Dataset 2 (RSS) |
|---|---|---|
| Candidate pairs | 4,754 | 7,657 |
| Near-duplicates (≥ 0.95) | 1,253 | — |
| **Same-event pairs** | **618** | **121** |
| Manual check | 100 random pairs | all 121 pairs |
| Exact same event (`2`) | 66 | 56 |
| Same story (`1`) | 19 | 34 |
| Unrelated (`0`) | 15 | 31 |
| **Exact same event** | **66%** | **46%** |
| **Related (1 or 2)** | **85%** | **74%** |

**Labels (both datasets):**
`2` = exactly the same event · `1` = same story, different development · `0` = unrelated

---

## 🔍 Error Analysis

| Error type | Example |
|---|---|
| Broken NER tokens | «أمم» matched Nations League with Africa Cup |
| Broad names | «الأهلي», «قطر» appear in many unrelated stories |
| Same actor, different action | two different condemnations by the same country |
| Spelling variants | ترامب / ترمب , السعودية / المملكة العربية السعودية |

---

## 📁 Files

```
matching.ipynb                     # full pipeline for both datasets (run on Kaggle)
results/
├── pairs_snn.csv                  # Dataset 1 pairs (same_event + near_duplicate)
├── pairs_rss.csv                  # Dataset 2 pairs
├── check_100.csv                  # manual evaluation, Dataset 1
└── check_rss_121_labeled.csv      # manual evaluation, Dataset 2 (0 / 1 / 2)
```

---

## ▶️ How to Run

1. Open `matching.ipynb` on Kaggle.
2. Add inputs: `news-bias-data` and `news-bias-rss`.
3. Settings: **GPU T4** and **Internet On**.
4. **Run All** (~10 minutes). Outputs are saved to `/kaggle/working/`.
