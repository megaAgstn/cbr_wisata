import numpy as np

def get_recommendation(df, user_prefs):
    # Bobot kesamaan
    w_jenis = 0.6
    w_harga = 0.4

    # Score awal
    df["score"] = 0.0

    # 1. Similarity jenis (sama = 1, beda = 0)
    df["score"] += (df["jenis"] == user_prefs["jenis"]).astype(int) * w_jenis

    # 2. Similarity harga (semakin dekat → makin tinggi)
    df["score"] += np.clip(
        1 - (df["harga"] - user_prefs["harga"]).abs() / (user_prefs["harga"] + 1),
        0,
        1
    ) * w_harga

    # 3. Tambahkan rating sebagai pengurutan sekunder (tanpa bobot)
    df = df.sort_values(by=["score", "rating"], ascending=False)

    # Ambil 5 rekomendasi teratas
    return df.head(5)
