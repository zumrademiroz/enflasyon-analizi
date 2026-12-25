from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

import grafikler

st.set_page_config(page_title="Enflasyon ve İşsizlik Analizi", layout="wide")

# Colab'da CSV, app.py'nin yanındadır; tarayıcıda (stlite) dosyalar çalışma klasörüne bağlanır
KLASOR = Path(__file__).parent if "__file__" in globals() else Path(".")
CSV = KLASOR / "makro.csv"


@st.cache_data
def veri_yukle():
    """CSV'yi bir kez okur; sonuç önbellekte (cache) tutulur."""
    return pd.read_csv(CSV, parse_dates=["zaman"])


def goster(fig):
    st.pyplot(fig)
    plt.close(fig)          # belleği boşalt; yoksa her etkileşimde grafikler birikir


tum = veri_yukle()
ilk, son = int(tum["yil"].min()), int(tum["yil"].max())

st.title("Enflasyon ve İşsizlik İlişkisi")
st.caption(
    f"Veri: Dünya Bankası WDI (Kaggle panel) · {ilk} - {son} · "
    f"{tum['ulke'].nunique()} ülke · yıllık gözlemler"
)

# ---- Kenar çubuğu: kullanıcının değiştirebildiği filtreler ----
st.sidebar.header("Filtreler")
yil_alt = st.sidebar.slider("Başlangıç yılı", ilk, son, ilk, step=1)
yillar = ["Tümü"] + sorted(tum["ulke"].unique())
ulke = st.sidebar.selectbox("Ülke", yillar)
min_enflasyon = st.sidebar.slider(
    "Minimum enflasyon (%)", -10.0, 60.0, -10.0, step=1.0
)

df = tum[(tum["yil"] >= yil_alt) & (tum["enflasyon"] >= min_enflasyon)]
if ulke != "Tümü":
    df = df[df["ulke"] == ulke]
if df.empty:
    st.warning("Bu filtrelerle eşleşen kayıt yok. Filtreleri gevşetin.")
    st.stop()

# ---- Özet kartları ----
m = grafikler.ozet_metrikler(df)
k1, k2, k3, k4 = st.columns(4)
k1.metric("Toplam gözlem", grafikler.sayi_tr(m["toplam"]))
k2.metric("Ülke sayısı", grafikler.sayi_tr(m["ulke_sayisi"]))
k3.metric("Ortalama enflasyon", f"%{m['ort_enflasyon']:.1f}")
k4.metric("Ortalama işsizlik", f"%{m['ort_issizlik']:.1f}")
st.caption(
    f"En yüksek enflasyon: {m['en_yuksek_ulke']} ({m['en_yuksek_yil']}) · "
    f"%{m['en_yuksek']:.1f}"
)

# ---- Sekmeler ----
sek1, sek2, sek3 = st.tabs(["Yıllara göre", "Dağılımlar", "Sıralama ve tablo"])

with sek1:
    goster(grafikler.grafik_yillik(df))

with sek2:
    sol, sag = st.columns(2)
    with sol:
        goster(grafikler.grafik_dagilim(df))
    with sag:
        goster(grafikler.grafik_ilisski(df))
    goster(grafikler.grafik_ulkeler(df))

with sek3:
    goster(grafikler.grafik_ulke_harita(df))
    st.dataframe(
        df.nlargest(20, "enflasyon")[["yil", "ulke", "enflasyon", "issizlik"]]
    )

st.divider()
st.caption(
    "Eğitim amaçlı bir uygulamadır; resmî kaynak değildir. "
    "Veri: Dünya Bankası World Development Indicators."
)
