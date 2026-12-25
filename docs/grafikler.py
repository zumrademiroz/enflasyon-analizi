"""Rapor grafikleri: her fonksiyon bir Matplotlib Figure döndürür."""
import matplotlib.pyplot as plt

LACIVERT, SARI, ACIK_MAVI = "#1B4181", "#FFB800", "#8FADE0"


def sayi_tr(n):
    """12345 -> '12.345' (Türkçe binlik ayracı)."""
    return f"{n:,}".replace(",", ".")


def ozet_metrikler(df):
    """Rapor ve uygulama kartlarında gösterilen özet sayılar."""
    en_yuksek = df.loc[df["enflasyon"].idxmax()]
    return {
        "toplam": len(df),
        "ulke_sayisi": df["ulke"].nunique(),
        "en_yuksek": en_yuksek["enflasyon"],
        "en_yuksek_ulke": en_yuksek["ulke"],
        "en_yuksek_yil": int(en_yuksek["yil"]),
        "ort_enflasyon": df["enflasyon"].mean(),
        "med_enflasyon": df["enflasyon"].median(),
        "ort_issizlik": df["issizlik"].mean(),
    }


def grafik_yillik(df):
    """Yıllara göre ortalama enflasyon (ilk ve son yıl eksik olabilir -> açık renk)."""
    seri = df.groupby("yil")["enflasyon"].mean()
    renkler = [LACIVERT] * len(seri)
    renkler[0] = renkler[-1] = ACIK_MAVI

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(seri.index.astype(str), seri.values, color=renkler)
    for x, y in enumerate(seri.values):
        ax.text(x, y, f"{y:.1f}", ha="center", va="bottom", fontsize=7)
    ax.set_title("Yıllara Göre Ortalama Enflasyon (açık renk: eksik yıl)")
    ax.set_xlabel("Yıl")
    ax.set_ylabel("Ortalama enflasyon (%)")
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def grafik_dagilim(df):
    """Enflasyon dağılımı; log ölçekte sağ kuyruğun uzunluğu görünür."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["enflasyon"].clip(-10, 100), bins=30, color=LACIVERT, edgecolor="white")
    ax.set_yscale("log")
    ax.set_title("Enflasyon Dağılımı (log ölçek)")
    ax.set_xlabel("Enflasyon (%)")
    ax.set_ylabel("Gözlem sayısı (log)")
    fig.tight_layout()
    return fig


def grafik_ilisski(df):
    """İşsizlik - enflasyon ilişkisi (Phillips eğrisi); noktalar yıla göre renkli."""
    fig, ax = plt.subplots(figsize=(6, 4))
    nokta = ax.scatter(
        df["issizlik"], df["enflasyon"].clip(0, 60),
        c=df["yil"], cmap="viridis", s=8, alpha=0.4, edgecolor="none",
    )
    fig.colorbar(nokta, ax=ax, label="Yıl")
    ax.set_title("İşsizlik ve Enflasyon İlişkisi")
    ax.set_xlabel("İşsizlik oranı (%)")
    ax.set_ylabel("Enflasyon (%)")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def grafik_ulke_harita(df):
    """Ülkelerin ortalama enflasyonu; renk ve boyut değeri gösterir."""
    ozet = (
        df.groupby(["ulke_kodu", "ulke"])["enflasyon"]
        .mean()
        .reset_index()
        .nlargest(60, "enflasyon")
    )
    fig, ax = plt.subplots(figsize=(9, 4.8))
    # ISO3 kodu -> kabaca enlem/boylam yerine sıralı gösterim (kıyı çizgisi yok)
    nokta = ax.scatter(
        range(len(ozet)), ozet["enflasyon"],
        c=ozet["enflasyon"], cmap="YlOrRd", s=60, alpha=0.85, edgecolor="none",
    )
    ax.set_xticks(range(len(ozet)))
    ax.set_xticklabels(ozet["ulke"], rotation=90, fontsize=7)
    fig.colorbar(nokta, ax=ax, label="Ortalama enflasyon (%)")
    ax.set_title("Ortalama Enflasyonu En Yüksek 60 Ülke")
    ax.set_ylabel("Ortalama enflasyon (%)")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    return fig


def grafik_ulkeler(df, n=10):
    """Ortalama enflasyonu en yüksek n ülke (yatay çubuk, en az 20 gözlem)."""
    ozet = df.groupby("ulke").agg(gozlem=("enflasyon", "count"), ort=("enflasyon", "mean"))
    ozet = ozet[ozet["gozlem"] >= 20]["ort"].nlargest(n).sort_values()

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.barh(ozet.index, ozet.values, color=LACIVERT)
    ax.set_title(f"Ortalama Enflasyonu En Yüksek {n} Ülke")
    ax.set_xlabel("Ortalama enflasyon (%)")
    ax.grid(axis="x", alpha=0.3)
    ax.set_axisbelow(True)
    fig.tight_layout()
    return fig
