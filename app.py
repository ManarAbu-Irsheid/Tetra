import os
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Tetra - Person 4 Demo", layout="wide")
st.title("مقارنة التحيز والمعلومات المحذوفة (Tetra)")

csv_path = os.path.join(os.path.dirname(__file__), "outputs", "pair_analysis.csv")
df = pd.read_csv(csv_path)

pair_ids = df["pair_id"].astype(str).tolist()
selected_id = st.selectbox("اختر زوج الأخبار", pair_ids)
row = df[df["pair_id"].astype(str) == selected_id].iloc[0]

col1, col2 = st.columns(2)
with col1:
    st.subheader(f"المصدر 1: {row['source_1']}")
    st.write(row["text_1"])
    st.markdown(f"**كلمات محمّلة:** {row.get('loaded_only_1') or 'لا يوجد'}")
    st.markdown(f"**أرقام غير موجودة في 2:** {row.get('nums_only_in_1') or 'لا يوجد'}")
    st.markdown(f"**أسماء/كيانات غير موجودة في 2:** {row.get('names_only_in_1') or 'لا يوجد'}")

with col2:
    st.subheader(f"المصدر 2: {row['source_2']}")
    st.write(row["text_2"])
    st.markdown(f"**كلمات محمّلة:** {row.get('loaded_only_2') or 'لا يوجد'}")
    st.markdown(f"**أرقام غير موجودة في 1:** {row.get('nums_only_in_2') or 'لا يوجد'}")
    st.markdown(f"**أسماء/كيانات غير موجودة في 1:** {row.get('names_only_in_2') or 'لا يوجد'}")

st.divider()
heatmap_path = os.path.join(os.path.dirname(__file__), "outputs", "pairs_heatmap.png")
if os.path.exists(heatmap_path):
    st.image(heatmap_path, use_container_width=True)
