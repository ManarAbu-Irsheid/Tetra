import os, re
import pandas as pd

AR_STOPWORDS = {
    "في", "من", "على", "إلى", "عن", "مع", "هذا", "هذه", "ذلك", "التي", "الذي",
    "كان", "كانت", "أن", "إن", "لا", "ما", "لم", "لن", "قد", "تم", "حيث", "بين",
    "أو", "و", "ثم", "كما", "بعد", "قبل", "حول", "ضمن", "عبر", "وفق", "قال", "قالت"
}

LOADED_LEXICON = {
    "ميليشيا", "عصابة", "نظام", "انقلاب", "احتلال", "عدوان", "مرتزقة", "إرهابي",
    "تطرف", "تحريض", "تضليل", "مزاعم", "أزمة", "كارثة", "انهيار", "بطولة", "تحرير"
}

def tokenize_ar(text: str):
    tokens = re.findall(r"[\u0600-\u06FF]{2,}", str(text))
    return [t for t in tokens if t not in AR_STOPWORDS]

def extract_numbers(text: str):
    return set(re.findall(r"[\d٠-٩]+(?:[.,][\d٠-٩]+)?%?", str(text)))

def extract_candidate_names(text: str):
    words = re.findall(r"[\u0600-\u06FF]{3,}", str(text))
    candidates = set()
    for i, w in enumerate(words):
        if w not in AR_STOPWORDS and not w.startswith("ال"):
            if i + 1 < len(words) and words[i + 1] not in AR_STOPWORDS:
                candidates.add(f"{w} {words[i + 1]}")
            candidates.add(w)
    return candidates

def compare_pair(row, loaded_vocab=LOADED_LEXICON):
    t1, t2 = row["text_1"], row["text_2"]
    tok1, tok2 = set(tokenize_ar(t1)), set(tokenize_ar(t2))
    loaded_1 = sorted(tok1 & loaded_vocab)
    loaded_2 = sorted(tok2 & loaded_vocab)
    num1, num2 = extract_numbers(t1), extract_numbers(t2)
    names1, names2 = extract_candidate_names(t1), extract_candidate_names(t2)
    return pd.Series({
        "loaded_count_1": len(loaded_1),
        "loaded_count_2": len(loaded_2),
        "loaded_only_1": ", ".join(loaded_1[:15]),
        "loaded_only_2": ", ".join(loaded_2[:15]),
        "nums_only_in_1": ", ".join(sorted(num1 - num2)),
        "nums_only_in_2": ", ".join(sorted(num2 - num1)),
        "names_only_in_1": ", ".join(sorted(list(names1 - names2))[:15]),
        "names_only_in_2": ", ".join(sorted(list(names2 - names1))[:15]),
    })

def run_analysis(pairs_std: pd.DataFrame, out_csv: str = "outputs/pair_analysis.csv"):
    os.makedirs(os.path.dirname(out_csv), exist_ok=True)
    analysis_df = pairs_std.join(pairs_std.apply(compare_pair, axis=1))
    analysis_df.to_csv(out_csv, index=False, encoding="utf-8-sig")
    return analysis_df
