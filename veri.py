"""Kaggle makroekonomik panel verisini yükler ve temizler."""
import pandas as pd

KAYNAK = "global_macro_panel_2000_2025.csv"

# Veri setinden kullanılacak sütunlar: ülke kimliği, zaman ve ölçüm değerleri
KULLANILAN = [
    "country_code",            # ISO3 ülke kodu (ör. TUR)
    "country_name",            # ülke adı
    "year",                    # gözlem yılı (2000-2025)
    "inflation_cpi_pct",       # enflasyon: TÜFE yıllık değişim (%)
    "unemployment_rate_pct",   # işsizlik oranı (%)
    "gdp_per_capita_usd",      # kişi başına GSYH (ABD doları)
]


def ham_veri(yol=KAYNAK):
    """CSV'yi okur ve yalnızca kullanılacak sütunları döndürür."""
    df = pd.read_csv(yol)
    return df[KULLANILAN].copy()


def temizle(ham):
    """Ham tabloyu analize hazırlar: eksikler, veri tipleri, yeni sütunlar."""
    df = ham.dropna(subset=["inflation_cpi_pct", "unemployment_rate_pct"]).copy()
    df = df[df["inflation_cpi_pct"] >= -100]          # hiperenflasyon uçlarını kırp

    df.columns = ["ulke_kodu", "ulke", "yil", "enflasyon", "issizlik", "kisi_basi_gelir"]

    df["yil"] = df["yil"].astype(int)
    df["zaman"] = pd.to_datetime(df["yil"].astype(str), format="%Y")
    df["sinif"] = pd.cut(
        df["enflasyon"],
        bins=[-100, 0, 2, 5, 10, 20, 10000],
        labels=["< 0 (deflasyon)", "0-2", "2-5", "5-10", "10-20", "20+"],
        right=False,
    )
    return df.reset_index(drop=True)
