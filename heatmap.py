import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def build_heatmaps(analysis_df: pd.DataFrame, out_dir: str = "/kaggle/working/outputs"):
    os.makedirs(out_dir, exist_ok=True)
    top_n = analysis_df.head(25).copy()

    matrix_df = pd.DataFrame({
        "Loaded_1": top_n["loaded_count_1"],
        "Loaded_2": top_n["loaded_count_2"],
        "Nums_Only_1": top_n["nums_only_in_1"].fillna("").apply(
            lambda s: len([x for x in str(s).split(",") if x.strip()])
        ),
        "Nums_Only_2": top_n["nums_only_in_2"].fillna("").apply(
            lambda s: len([x for x in str(s).split(",") if x.strip()])
        ),
    }, index=top_n["pair_id"].astype(str))

    plt.figure(figsize=(10, 8))
    sns.heatmap(matrix_df, annot=True, fmt="d", cmap="YlOrRd")
    plt.title("Bias & Omission Heatmap (SNN Sample)")
    plt.xlabel("Metric")
    plt.ylabel("Pair ID")
    plt.tight_layout()
    plt.savefig(os.path.join(out_dir, "pairs_heatmap.png"), dpi=200)
    plt.close()
