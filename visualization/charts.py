
from pathlib import Path

import pandas as pd
import plotly.express as px


BASE_DIR = Path(__file__).resolve().parent.parent

BENCHMARK_FILE = (
    BASE_DIR / "benchmarking" / "hasil_benchmark.csv"
)


def load_benchmark_results():
    """
    Membaca hasil pengujian benchmark.
    """
    if not BENCHMARK_FILE.is_file():
        raise FileNotFoundError(
            f"File benchmark tidak ditemukan: {BENCHMARK_FILE}"
        )

    df = pd.read_csv(BENCHMARK_FILE)

    required_columns = [
        "format",
        "metode",
        "waktu_loading_detik",
        "waktu_pencarian_detik",
        "total_waktu_detik"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Kolom {column} tidak ditemukan dalam hasil benchmark."
            )

    return df


def get_benchmark_summary():
    """
    Menghitung rata-rata waktu dari setiap kombinasi.
    """
    df = load_benchmark_results()

    summary = (
        df.groupby(["format", "metode"])[
            [
                "waktu_loading_detik",
                "waktu_pencarian_detik",
                "total_waktu_detik"
            ]
        ]
        .mean()
        .reset_index()
    )

    return summary


def create_loading_chart():
    """
    Grafik perbandingan waktu pemuatan dataset.
    """
    summary = get_benchmark_summary()

    fig = px.bar(
        summary,
        x="format",
        y="waktu_loading_detik",
        color="metode",
        barmode="group",
        text_auto=".3f",
        title="Perbandingan Waktu Loading CSV dan Parquet",
        labels={
            "format": "Format Dataset",
            "waktu_loading_detik": "Waktu Loading (detik)",
            "metode": "Metode Pemrosesan"
        }
    )

    fig.update_layout(
        xaxis_title="Format Dataset",
        yaxis_title="Waktu (detik)",
        legend_title="Metode"
    )

    return fig


def create_search_chart():
    """
    Grafik perbandingan waktu pencarian produk.
    """
    summary = get_benchmark_summary()

    fig = px.bar(
        summary,
        x="format",
        y="waktu_pencarian_detik",
        color="metode",
        barmode="group",
        text_auto=".3f",
        title="Perbandingan Waktu Pencarian Produk",
        labels={
            "format": "Format Dataset",
            "waktu_pencarian_detik": "Waktu Pencarian (detik)",
            "metode": "Metode Pemrosesan"
        }
    )

    fig.update_layout(
        xaxis_title="Format Dataset",
        yaxis_title="Waktu (detik)",
        legend_title="Metode"
    )

    return fig


def create_total_time_chart():
    """
    Grafik perbandingan total waktu pemrosesan.
    """
    summary = get_benchmark_summary()

    fig = px.bar(
        summary,
        x="format",
        y="total_waktu_detik",
        color="metode",
        barmode="group",
        text_auto=".3f",
        title="Perbandingan Total Waktu Pemrosesan",
        labels={
            "format": "Format Dataset",
            "total_waktu_detik": "Total Waktu (detik)",
            "metode": "Metode Pemrosesan"
        }
    )

    fig.update_layout(
        xaxis_title="Format Dataset",
        yaxis_title="Total Waktu (detik)",
        legend_title="Metode"
    )

    return fig
