import sys, os
# Tambah path agar folder src bisa ditemukan Streamlit Cloud
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
from src.cbr import get_recommendation
from src.utils import load_data

# ===============================
#  BACKGROUND IMAGE
# ===============================
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://images.unsplash.com/photo-1507525428034-b723cf961d3e");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
}

[data-testid="stHeader"] {
    background: rgba(0,0,0,0);
}

block-container {
    background-color: rgba(255,255,255,0.0);
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ===============================
#  TITLE
# ===============================
st.title("🌴 Sistem Rekomendasi Wisata di Banyuwangi")

# ===============================
#  LOAD DATA
# ===============================
df = load_data()

# ===============================
#  FORM INPUT
# ===============================
st.write("Masukkan preferensi Anda untuk mendapatkan rekomendasi wisata terbaik.")

jenis = st.selectbox("Jenis wisata:", sorted(df["jenis"].unique()))
maks_harga = st.number_input("Maksimal harga tiket (Rp):", 0, 300000, 20000)

user_prefs = {
    "jenis": jenis,
    "harga": maks_harga
}

# ===============================
#  BUTTON REKOMENDASI
# ===============================
if st.button("Cari Rekomendasi"):

    df_filtered = df[df["jenis"] == jenis]

    if df_filtered.empty:
        st.warning("Tidak ada wisata dengan jenis tersebut.")
    else:
        rekom = get_recommendation(df_filtered, user_prefs)

        rekom = rekom.reset_index(drop=True)
        rekom.index = rekom.index + 1

        st.write("### Hasil Rekomendasi Wisata:")

        st.dataframe(
            rekom[["nama", "tempat", "jenis", "harga", "rating"]]
        )
