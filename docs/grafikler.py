"""Rapor grafikleri: her fonksiyon bir Matplotlib Figure döndürür."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

LACIVERT, SARI, ACIK_MAVI = "#1B4181", "#FFB800", "#8FADE0"

# --- Dünya haritası için kaba kara parçası kutuları (enlem0, enlem1, boylam0, boylam1) ---
KARALAR = [
    (-35, 37, -18, 52),      # Afrika
    (36, 71, -10, 40),       # Avrupa
    (5, 78, 40, 180),        # Asya (kuzey)
    (-10, 8, 95, 141),       # Güneydoğu Asya
    (15, 72, -168, -52),     # Kuzey Amerika
    (-56, 13, -82, -34),     # Güney Amerika
    (-44, -10, 113, 154),    # Avustralya
    (60, 84, -75, -15),      # Grönland
]

# ISO3 kodu -> yaklaşık merkez (enlem, boylam). Grafikte nokta konumu için.
ULKE_KONUM = {
    "TUR": (39.0, 35.0), "USA": (39.0, -98.0), "BRA": (-10.0, -52.0),
    "ARG": (-35.0, -64.0), "CHN": (35.0, 105.0), "IND": (22.0, 79.0),
    "RUS": (60.0, 95.0), "AUS": (-25.0, 134.0), "ZAF": (-29.0, 24.0),
    "EGY": (27.0, 30.0), "NGA": (9.0, 8.0), "DEU": (51.0, 10.0),
    "FRA": (46.0, 2.0), "GBR": (54.0, -2.0), "ITA": (42.0, 12.0),
    "ESP": (40.0, -4.0), "MEX": (23.0, -102.0), "CAN": (56.0, -106.0),
    "JPN": (36.0, 138.0), "KOR": (36.0, 128.0), "IDN": (-2.0, 118.0),
    "PAK": (30.0, 70.0), "IRN": (32.0, 53.0), "IRQ": (33.0, 44.0),
    "SAU": (24.0, 45.0), "UKR": (49.0, 32.0), "POL": (52.0, 20.0),
    "NLD": (52.0, 5.0), "BEL": (51.0, 4.0), "SWE": (62.0, 15.0),
    "NOR": (61.0, 9.0), "FIN": (64.0, 26.0), "GRC": (39.0, 22.0),
    "PRT": (39.0, -8.0), "COL": (4.0, -72.0), "PER": (-10.0, -76.0),
    "CHL": (-33.0, -71.0), "VEN": (7.0, -66.0), "ETH": (9.0, 40.0),
    "KEN": (0.0, 38.0), "TZA": (-6.0, 35.0), "GHA": (8.0, -1.0),
    "MAR": (32.0, -6.0), "DZA": (28.0, 3.0), "TUN": (34.0, 9.0),
    "LBY": (27.0, 17.0), "SDN": (15.0, 30.0), "SYR": (35.0, 38.0),
    "JOR": (31.0, 36.0), "ISR": (31.0, 35.0), "LBN": (34.0, 36.0),
    "AZE": (40.0, 48.0), "GEO": (42.0, 44.0), "ARM": (40.0, 45.0),
    "KAZ": (48.0, 67.0), "UZB": (41.0, 64.0), "AFG": (34.0, 66.0),
    "BGD": (24.0, 90.0), "LKA": (7.0, 81.0), "THA": (15.0, 101.0),
    "VNM": (16.0, 106.0), "MYS": (4.0, 102.0), "PHL": (13.0, 122.0),
    "NZL": (-41.0, 174.0), "IRL": (53.0, -8.0), "AUT": (47.0, 14.0),
    "CHE": (47.0, 8.0), "CZE": (50.0, 15.0), "HUN": (47.0, 20.0),
    "ROU": (46.0, 25.0), "BGR": (43.0, 25.0), "SRB": (44.0, 21.0),
    "HRV": (45.0, 16.0), "SVK": (49.0, 19.0), "DNK": (56.0, 10.0),
    "CUB": (22.0, -80.0), "GTM": (15.0, -90.0), "ECU": (-2.0, -78.0),
    "BOL": (-17.0, -65.0), "PRY": (-23.0, -58.0), "URY": (-33.0, -56.0),
    "ZWE": (-20.0, 30.0), "ZMB": (-15.0, 30.0), "MOZ": (-18.0, 35.0),
    "AGO": (-12.0, 18.0), "CMR": (6.0, 12.0), "CIV": (8.0, -5.0),
    "SEN": (14.0, -14.0), "MLI": (17.0, -4.0), "NER": (17.0, 8.0),
    "TCD": (15.0, 19.0), "SOM": (5.0, 46.0), "UGA": (1.0, 32.0),
    "YEM": (16.0, 48.0), "OMN": (21.0, 57.0), "ARE": (24.0, 54.0),
    "KWT": (29.0, 48.0), "QAT": (25.0, 51.0), "BHR": (26.0, 51.0),
    "MNG": (46.0, 103.0), "NPL": (28.0, 84.0), "MMR": (22.0, 96.0),
    "KHM": (13.0, 105.0), "LAO": (18.0, 104.0), "TWN": (24.0, 121.0),
    "PRK": (40.0, 127.0), "TJK": (39.0, 71.0), "TKM": (39.0, 59.0),
    "KGZ": (41.0, 75.0), "BLR": (53.0, 28.0), "LTU": (55.0, 24.0),
    "LVA": (57.0, 25.0), "EST": (59.0, 26.0), "MDA": (47.0, 29.0),
    "BIH": (44.0, 18.0), "MKD": (41.0, 22.0), "ALB": (41.0, 20.0),
    "SVN": (46.0, 15.0), "ISL": (65.0, -18.0), "LUX": (50.0, 6.0),
    "CYP": (35.0, 33.0), "MLT": (36.0, 14.0), "PAN": (9.0, -80.0),
    "CRI": (10.0, -84.0), "HND": (15.0, -87.0), "SLV": (13.0, -89.0),
    "NIC": (13.0, -85.0), "DOM": (19.0, -70.0), "HTI": (19.0, -72.0),
    "JAM": (18.0, -77.0), "TTO": (11.0, -61.0), "BHS": (25.0, -77.0),
    "SUR": (4.0, -56.0), "GUY": (5.0, -59.0), "BEN": (9.0, 2.0),
    "TGO": (8.0, 1.0), "BFA": (13.0, -2.0), "GIN": (11.0, -11.0),
    "SLE": (8.0, -12.0), "LBR": (6.0, -10.0), "GMB": (13.0, -15.0),
    "GNB": (12.0, -15.0), "MRT": (20.0, -11.0), "GAB": (0.0, 12.0),
    "COG": (-1.0, 15.0), "COD": (-3.0, 24.0), "CAF": (7.0, 21.0),
    "SSD": (7.0, 31.0), "ERI": (15.0, 39.0), "DJI": (12.0, 43.0),
    "RWA": (-2.0, 30.0), "BDI": (-3.0, 30.0), "MWI": (-13.0, 34.0),
    "MDG": (-20.0, 47.0), "MUS": (-20.0, 58.0), "NAM": (-23.0, 17.0),
    "BWA": (-22.0, 24.0), "LSO": (-30.0, 28.0), "SWZ": (-27.0, 32.0),
    "FJI": (-18.0, 178.0), "PNG": (-6.0, 145.0), "SLB": (-8.0, 160.0),
}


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


def grafik_buyukluk(df):
    """Enflasyon dağılımı; log ölçekte sağ kuyruğun uzunluğu görünür."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(df["enflasyon"].clip(-10, 100), bins=30, color=LACIVERT, edgecolor="white")
    ax.set_yscale("log")
    ax.set_title("Enflasyon Dağılımı (log ölçek)")
    ax.set_xlabel("Enflasyon (%)")
    ax.set_ylabel("Gözlem sayısı (log)")
    fig.tight_layout()
    return fig


def grafik_derinlik(df):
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


def grafik_harita(df):
    """Ülkelerin ortalama enflasyonu dünya haritası üzerinde.

    Konum sözlüğünde karşılığı olan ülkeler nokta olarak çizilir;
    nokta rengi ve boyutu ortalama enflasyonu gösterir.
    """
    ozet = df.groupby(["ulke_kodu", "ulke"])["enflasyon"].mean().reset_index()
    ozet["enlem"] = ozet["ulke_kodu"].map(lambda k: ULKE_KONUM.get(k, (None, None))[0])
    ozet["boylam"] = ozet["ulke_kodu"].map(lambda k: ULKE_KONUM.get(k, (None, None))[1])
    ozet = ozet.dropna(subset=["enlem", "boylam"])

    fig, ax = plt.subplots(figsize=(10, 5.2))
    # kara parçalarını soluk gri kutularla göster
    for e0, e1, b0, b1 in KARALAR:
        ax.add_patch(Rectangle((b0, e0), b1 - b0, e1 - e0,
                               facecolor="#E8E8E8", edgecolor="#CCCCCC", zorder=1))
    nokta = ax.scatter(
        ozet["boylam"], ozet["enlem"],
        c=ozet["enflasyon"], cmap="YlOrRd",
        s=(ozet["enflasyon"].clip(0, 60) / 3 + 8),
        alpha=0.9, edgecolor="black", linewidth=0.4, zorder=2,
    )
    fig.colorbar(nokta, ax=ax, label="Ortalama enflasyon (%)", shrink=0.8)
    ax.set_xlim(-180, 180)
    ax.set_ylim(-60, 85)
    ax.set_title("Ortalama Enflasyonun Dünya Haritasındaki Dağılımı")
    ax.set_xlabel("Boylam")
    ax.set_ylabel("Enlem")
    ax.grid(alpha=0.25, zorder=0)
    ax.set_axisbelow(True)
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
