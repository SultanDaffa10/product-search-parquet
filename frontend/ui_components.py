import pandas as pd
import streamlit as st

from visualization.charts import (
    load_benchmark_results,
    get_benchmark_summary,
    create_loading_chart,
    create_search_chart,
    create_total_time_chart,
)


# Tema terang + warna komponen bawaan Streamlit
for key, value in {
    "base": "light",
    "primaryColor": "#1F5C4A",
    "secondaryBackgroundColor": "#FFFFFF",
    "showWidgetBorder": True,
    "chartCategoricalColors": ["#1F5C4A", "#E3A32B"],
}.items():
    st._config.set_option(f"theme.{key}", value)


# =========================================================
# VISUAL IDENTITY: hijau botol + krem + mustard
# =========================================================

PALETTE = {
    "text": "#24302A",
    "muted": "#5A655F",
    "sage": "#1F5C4A",
    "border": "#E2DCC8",
    "sand": "#E3A32B",
    "olive_light": "#8FB3A3",
}


def apply_design():
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display&display=swap');

:root { --ink:#24302A; --muted:#5A655F; --line:#E2DCC8; }

html, body, [class*="css"] { font-family:'DM Sans',sans-serif; color:var(--ink); }
.stApp { background:#F7F4EA; }
[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1190px; padding-top:2.35rem; padding-bottom:4rem; }
h1,h2,h3,h4 { color:var(--ink) !important; font-family:'DM Sans',sans-serif !important;
    letter-spacing:-0.45px; }
h2 { font-size:1.48rem !important; font-weight:600 !important; }
h3 { font-size:1.08rem !important; font-weight:600 !important; }
p, label { color:var(--ink); }
[data-testid="stCaptionContainer"] p { color:var(--muted); font-size:.79rem;
    line-height:1.65; }

[data-testid="stCaptionContainer"] { opacity:1; }

/* Sidebar */
[data-testid="stSidebar"] { background:#173F35; }
[data-testid="stSidebar"] > div:first-child { padding-top:2rem; }
[data-testid="stSidebar"] label p { color:#FBF8EE; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color:#B9CDC4; }
[data-testid="stSidebar"] hr { border-color:#35594F; }
.ps-brand { color:#F2C14E; font-size:.78rem; font-weight:700; letter-spacing:2.4px;
    margin:.2rem 0 2.7rem 0; }
.ps-side-title { color:#FBF8EE; font-size:1.02rem; font-weight:600; margin-bottom:.85rem; }
.ps-side-copy { color:#B9CDC4; font-size:.81rem; line-height:1.9; }
.ps-side-copy strong { color:#FBF8EE; font-weight:500; }

/* Hero */
.ps-hero { background:#173F35; border-radius:16px; padding:2.4rem 2.6rem;
    margin-bottom:2.15rem; }
.ps-eyebrow, .ps-section-label { color:#A86B0C; font-size:.67rem; font-weight:700;
    letter-spacing:1.9px; }
.ps-section-label { margin-bottom:.42rem; }
.ps-eyebrow { color:#F2C14E; margin-bottom:1rem; }
.ps-hero-title { color:#FBF8EE; font-family:'DM Serif Display',Georgia,serif;
    font-size:clamp(2.65rem,5vw,3.8rem); letter-spacing:-1.2px; line-height:1.12; }
.ps-hero-title em { color:#F2C14E; }
.ps-hero-description { color:#CBDBD3; font-size:.91rem; line-height:1.85;
    max-width:610px; margin-top:1rem; }

/* Kartu, form, tombol */
[data-testid="stMetric"] { background:#FFFFFF; border:1px solid var(--line);
    border-top:4px solid #E3A32B; border-radius:11px; padding:1.05rem 1.12rem; }
[data-testid="stMetricLabel"] { font-size:.78rem !important; }
[data-testid="stMetricValue"] { font-size:1.55rem !important; font-weight:600 !important; }
[data-testid="stForm"] { background:#E7EFE6; border:1px solid #CFDDD0;
    border-radius:11px; padding:1.35rem; }
.stFormSubmitButton > button, .stFormSubmitButton > button p {
    background:#1F5C4A; border-color:#1F5C4A; color:#FFFFFF; font-weight:600; }
.stFormSubmitButton > button { border-radius:8px; min-height:42px; }
.stFormSubmitButton > button:hover, .stFormSubmitButton > button:hover p {
    background:#173F35; border-color:#173F35; color:#F2C14E; }

[data-testid="stPlotlyChart"] { background:#FFFFFF; border:1px solid var(--line);
    border-radius:11px; padding:.45rem; overflow:hidden; }
hr { border-color:var(--line); margin-top:1.8rem; margin-bottom:1.8rem; }
.ps-footer { border-top:1px solid var(--line); margin-top:3rem; padding-top:1.2rem;
    color:var(--muted); font-size:.75rem; line-height:1.85; }
.ps-footer strong { color:var(--ink); font-weight:600; }
</style>
        """,
        unsafe_allow_html=True,
    )


def html(content, target=st):
    target.markdown(content, unsafe_allow_html=True)


def section(label, title):
    html(f'<div class="ps-section-label">{label}</div>')
    st.subheader(title)


def render_header():
    html(
        '<div class="ps-hero">'
        '<div class="ps-eyebrow">PRODUCT DATA / EXPLORATION</div>'
        '<div class="ps-hero-title">Product discovery,<br><em>made simple.</em></div>'
        '<div class="ps-hero-description">Jelajahi satu juta baris data produk. '
        'Temukan produk melalui pencarian dan filter, lalu amati perbedaan '
        'performa format CSV dan Parquet.</div></div>'
    )


def render_sidebar():
    side = st.sidebar
    html('<div class="ps-brand">PRODUCT SEARCH</div>', side)
    html('<div class="ps-side-title">Pengaturan dataset</div>', side)
    data_format = side.selectbox("Format penyimpanan", ["CSV", "Parquet"])
    engine = side.selectbox("Metode pemrosesan", ["Pandas", "PySpark"])
    side.divider()
    html('<div class="ps-side-title">Informasi proyek</div>', side)
    html(
        '<div class="ps-side-copy">Dataset<br><strong>Product records</strong><br><br>'
        'Skala data<br><strong>1.000.000 baris</strong><br><br>'
        'Lingkungan pemrosesan<br><strong>Local environment</strong></div>',
        side,
    )
    side.divider()
    side.caption("KOMPUTASI PARALEL DAN TERDISTRIBUSI")
    return data_format.lower(), engine


def render_dataset_overview(total_data, total_columns, data_format, engine, load_time):
    section("01 / DATASET OVERVIEW", "Ringkasan dataset")
    metrics = [
        ("Total produk", f"{total_data:,}"),
        ("Jumlah kolom", str(total_columns)),
        ("Format data", data_format.upper()),
        ("Pemrosesan", engine),
    ]
    for column, (label, value) in zip(st.columns(4), metrics):
        column.metric(label, value)
    st.caption(
        f"Waktu akses data: {load_time:.4f} detik. "
        "Waktu dapat dipengaruhi cache aplikasi."
    )


def render_search_form():
    st.divider()
    section("02 / PRODUCT DISCOVERY", "Temukan produk")
    st.caption("Cari nama produk atau gunakan filter untuk mempersempit hasil.")

    with st.form("product_search_form"):
        keyword = st.text_input(
            "Nama produk", placeholder="Contoh: Laptop, Smartphone, Sepatu",
        )
        left, right = st.columns(2)
        category = left.selectbox("Kategori", [
            "Semua", "Elektronik", "Fashion", "Makanan",
            "Peralatan Rumah", "Kesehatan", "Olahraga",
        ])
        province = right.selectbox("Provinsi", [
            "Semua", "Jawa Barat", "DKI Jakarta", "Jawa Tengah", "Jawa Timur",
            "Banten", "DI Yogyakarta", "Sumatera Utara", "Bali",
            "Sulawesi Selatan", "Kalimantan Timur",
        ])
        submitted = st.form_submit_button("Cari produk", width="stretch")

    return keyword, category, province, submitted


def render_search_results(display_data, total_result, search_time):
    st.divider()
    section("03 / SEARCH RESULTS", "Hasil pencarian")

    left, right = st.columns(2)
    left.metric("Produk ditemukan", f"{total_result:,}")
    right.metric("Waktu pencarian", f"{search_time:.4f} detik")

    if total_result:
        st.success(f"{total_result:,} produk ditemukan sesuai kriteria.")
        st.dataframe(display_data, width="stretch", hide_index=True)
        if total_result > 100:
            st.caption(f"Menampilkan 100 dari {total_result:,} produk.")
    else:
        st.info("Tidak ada produk yang cocok. Coba ubah kata kunci atau filter.")


def clean_benchmark_summary(summary):
    """Rapikan label tabel tanpa mengubah nama kolom sumber."""
    cleaned = summary.copy()

    def clean_label(value):
        if isinstance(value, str):
            return value.replace("_", " ").replace("-", " ").strip().title()
        return value

    cleaned.columns = [clean_label(col) for col in cleaned.columns]

    if isinstance(cleaned.index, pd.MultiIndex):
        cleaned.index = cleaned.index.set_names(
            [clean_label(name) for name in cleaned.index.names]
        )
        cleaned.index = cleaned.index.set_levels(
            [[clean_label(v) for v in level] for level in cleaned.index.levels]
        )
    else:
        cleaned.index = pd.Index(
            [clean_label(v) for v in cleaned.index],
            name=clean_label(cleaned.index.name),
        )

    for column in cleaned.select_dtypes(include=["object", "string"]).columns:
        cleaned[column] = cleaned[column].map(clean_label)

    return cleaned


def style_chart(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        colorway=[PALETTE["sage"], PALETTE["sand"], PALETTE["olive_light"]],
        font={"family": "DM Sans, sans-serif", "color": PALETTE["text"], "size": 12},
        title={"font": {"size": 16, "color": PALETTE["text"]}, "x": 0.02,
               "xanchor": "left"},
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.02,
                "xanchor": "right", "x": 1, "title_text": ""},
        margin={"l": 55, "r": 25, "t": 60, "b": 50},
    )
    fig.update_xaxes(showgrid=False, linecolor=PALETTE["border"], zeroline=False)
    fig.update_yaxes(gridcolor="#EEEEEA", linecolor=PALETTE["border"], zeroline=False)
    return fig


def render_benchmark():
    st.divider()
    section("04 / PERFORMANCE ANALYSIS", "Analisis performa")
    st.caption(
        "Perbandingan waktu pemuatan, pencarian, dan total pemrosesan "
        "berdasarkan data benchmark."
    )

    benchmark_data = load_benchmark_results()
    summary = clean_benchmark_summary(get_benchmark_summary())

    st.markdown("#### Ringkasan hasil benchmark")
    st.dataframe(summary.round(4), width="stretch", hide_index=False)

    for heading, chart_function in [
        ("Waktu pemuatan dataset", create_loading_chart),
        ("Waktu pencarian produk", create_search_chart),
        ("Total waktu pemrosesan", create_total_time_chart),
    ]:
        st.markdown(f"#### {heading}")
        st.plotly_chart(
            style_chart(chart_function()),
            width="stretch",
            config={"displayModeBar": False, "responsive": True},
        )

    st.caption(f"Sumber: {len(benchmark_data)} catatan pengujian benchmark lokal.")


def render_footer():
    html(
        '<div class="ps-footer"><strong>PRODUCT SEARCH &amp; FILTER</strong><br>'
        'Eksperimen pemrosesan data skala besar<br>'
        'Komputasi Paralel dan Terdistribusi</div>'
    )
