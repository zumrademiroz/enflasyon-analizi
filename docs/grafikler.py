"""Rapor grafikleri: her fonksiyon bir Matplotlib Figure döndürür."""
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

LACIVERT, SARI, ACIK_MAVI = "#1B4181", "#FFB800", "#8FADE0"

# --- Dünya haritası: kıtaların basitleştirilmiş kıyı çizgileri (enlem, boylam) ---
KITALAR = [
    [(-17, 15), (-16, 22), (-6, 36), (11, 37), (25, 32), (35, 31), (43, 12),
     (51, 12), (41, -1), (40, -10), (35, -19), (33, -26), (27, -34), (18, -35),
     (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8)],                      # Afrika
    [(-9, 43), (-9, 36), (0, 36), (3, 42), (12, 44), (19, 40), (29, 41),
     (30, 45), (38, 47), (40, 44), (30, 60), (25, 66), (15, 68), (5, 62),
     (-8, 58)],                                                          # Avrupa
    [(30, 45), (40, 40), (48, 38), (60, 25), (70, 20), (80, 8), (95, 8),
     (105, 10), (120, 15), (121, 22), (108, 20), (100, 14), (98, 10),
     (97, 16), (94, 20), (90, 22), (80, 30), (70, 38), (60, 42), (48, 50),
     (60, 70), (100, 78), (140, 70), (160, 60), (170, 66), (140, 50),
     (130, 35), (122, 30), (120, 22)],                                   # Asya
    [(-168, 66), (-140, 70), (-95, 72), (-75, 78), (-60, 58), (-70, 46),
     (-80, 32), (-97, 26), (-105, 20), (-118, 30), (-125, 40), (-130, 55),
     (-150, 60)],                                                        # Kuzey Amerika
    [(-81, 8), (-75, 11), (-60, 10), (-50, 0), (-35, -5), (-38, -15),
     (-48, -25), (-58, -35), (-62, -40), (-68, -52), (-75, -52), (-72, -40),
     (-71, -30), (-70, -18), (-78, -5)],                                 # Güney Amerika
    [(115, -22), (130, -12), (142, -11), (153, -25), (150, -37), (140, -38),
     (128, -32), (115, -34), (113, -26)],                                # Avustralya
    [(95, 5), (120, 0), (140, -5), (135, -9), (115, -9), (100, -3)],      # Endonezya
    [(43, -12), (50, -15), (50, -25), (45, -25)],                         # Madagaskar
    [(166, -46), (175, -42), (178, -37), (173, -34), (170, -44)],         # Yeni Zelanda
    [(130, 31), (141, 38), (145, 44), (142, 45), (135, 34)],              # Japonya
    [(-45, 60), (-20, 70), (-20, 82), (-60, 83), (-70, 76), (-55, 65)],   # Grönland
    [(-6, 50), (-2, 52), (0, 54), (-3, 58), (-6, 56)],                    # Britanya
]

# ISO3 kodu -> yaklaşık merkez (enlem, boylam). Noktaların konumu için.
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


def grafik_harita(df):
    """Ülkelerin ortalama enflasyonu dünya haritası üzerinde.

    Kıtalar basitleştirilmiş kıyı çizgileriyle gösterilir; her ülke ISO3
    kodundan bulunan koordinatına yerleştirilir, rengi ve boyutu ortalama
    enflasyonu anlatır. En yüksek beş ülkenin adı haritada yazılıdır.
    """
    ozet = df.groupby(["ulke_kodu", "ulke"])["enflasyon"].mean().reset_index()
    ozet["enlem"] = ozet["ulke_kodu"].map(lambda k: ULKE_KONUM.get(k, (None, None))[0])
    ozet["boylam"] = ozet["ulke_kodu"].map(lambda k: ULKE_KONUM.get(k, (None, None))[1])
    ozet = ozet.dropna(subset=["enlem", "boylam"]).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(11, 5.6))

    # kıtalar: soluk dolgu + ince sınır
    for kita in KITALAR:
        ax.add_patch(Polygon(kita, closed=True, facecolor="#EAEFF5",
                             edgecolor="#9FB0C4", linewidth=0.8, zorder=1))

    nokta = ax.scatter(
        ozet["boylam"], ozet["enlem"],
        c=ozet["enflasyon"], cmap="YlOrRd",
        s=(ozet["enflasyon"].clip(0, 70) * 1.6 + 14),
        alpha=0.95, edgecolor="#4A4A4A", linewidth=0.5, zorder=3,
    )
    fig.colorbar(nokta, ax=ax, label="Ortalama enflasyon (%)",
                 shrink=0.78, pad=0.02)

    # en yüksek beş ülkeyi adıyla işaretle
    for _, s in ozet.nlargest(5, "enflasyon").iterrows():
        ax.annotate(
            s["ulke"], (s["boylam"], s["enlem"]),
            textcoords="offset points", xytext=(7, 6),
            fontsize=8, color="#3A2A00",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="#C9A227", lw=0.6),
            zorder=4,
        )

    ax.set_xlim(-180, 180)
    ax.set_ylim(-62, 86)
    ax.set_title("Ortalama Enflasyonun Dünya Haritasındaki Dağılımı")
    ax.set_xlabel("Boylam")
    ax.set_ylabel("Enlem")
    ax.grid(alpha=0.22, zorder=0)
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
