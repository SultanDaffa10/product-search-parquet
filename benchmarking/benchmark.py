
from pathlib import Path
import sys
import time
import statistics

import pandas as pd

# Memastikan folder utama proyek dikenali Python
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.data_loader import load_data
from backend.spark_processor import (
    create_spark_session,
    load_spark_data
)
from backend.search_engine import search_and_filter


# ==========================================
# KONFIGURASI BENCHMARK
# ==========================================

OUTPUT_DIR = BASE_DIR / "benchmarking"
OUTPUT_FILE = OUTPUT_DIR / "hasil_benchmark.csv"

JUMLAH_PENGUJIAN = 5

KEYWORD = "Laptop"
CATEGORY = "Elektronik"
PROVINCE = "Jawa Barat"


# ==========================================
# FUNGSI BENCHMARK PANDAS
# ==========================================

def benchmark_pandas(data_format, run_number):

    # Mengukur waktu pemuatan dataset
    start_load = time.perf_counter()

    df = load_data(data_format)

    load_time = time.perf_counter() - start_load

    # Mengukur waktu pencarian dan filter
    start_search = time.perf_counter()

    result = search_and_filter(
        df,
        keyword=KEYWORD,
        category=CATEGORY,
        province=PROVINCE
    )

    total_result = len(result)

    search_time = time.perf_counter() - start_search

    return {
        "pengujian_ke": run_number,
        "format": data_format.upper(),
        "metode": "Pandas",
        "total_data": len(df),
        "produk_ditemukan": total_result,
        "waktu_loading_detik": round(load_time, 6),
        "waktu_pencarian_detik": round(search_time, 6),
        "total_waktu_detik": round(
            load_time + search_time, 6
        )
    }


# ==========================================
# FUNGSI BENCHMARK PYSPARK
# ==========================================

def benchmark_spark(spark, data_format, run_number):

    # Mengukur pemuatan dataset dan eksekusi pembacaan
    start_load = time.perf_counter()

    df = load_spark_data(
        spark,
        data_format
    )

    total_data = df.count()

    load_time = time.perf_counter() - start_load

    # Mengukur pencarian dan filter
    start_search = time.perf_counter()

    result = search_and_filter(
        df,
        keyword=KEYWORD,
        category=CATEGORY,
        province=PROVINCE
    )

    total_result = result.count()

    search_time = time.perf_counter() - start_search

    return {
        "pengujian_ke": run_number,
        "format": data_format.upper(),
        "metode": "PySpark",
        "total_data": total_data,
        "produk_ditemukan": total_result,
        "waktu_loading_detik": round(load_time, 6),
        "waktu_pencarian_detik": round(search_time, 6),
        "total_waktu_detik": round(
            load_time + search_time, 6
        )
    }


# ==========================================
# PROGRAM UTAMA
# ==========================================

def main():

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    spark = None
    results = []

    print("=" * 60)
    print("BENCHMARK CSV VS PARQUET")
    print("=" * 60)

    print(f"Jumlah pengujian : {JUMLAH_PENGUJIAN} kali")
    print(f"Kata kunci       : {KEYWORD}")
    print(f"Kategori         : {CATEGORY}")
    print(f"Provinsi         : {PROVINCE}")

    try:
        print("\nMembuat Spark Session...")
        spark = create_spark_session()

        combinations = [
            ("csv", "Pandas"),
            ("csv", "PySpark"),
            ("parquet", "Pandas"),
            ("parquet", "PySpark")
        ]

        for data_format, engine in combinations:

            print("\n" + "=" * 60)
            print(
                f"Format: {data_format.upper()} | "
                f"Metode: {engine}"
            )
            print("=" * 60)

            for run_number in range(
                1,
                JUMLAH_PENGUJIAN + 1
            ):

                print(
                    f"Pengujian ke-{run_number}...",
                    end=" "
                )

                if engine == "Pandas":
                    result = benchmark_pandas(
                        data_format,
                        run_number
                    )

                else:
                    result = benchmark_spark(
                        spark,
                        data_format,
                        run_number
                    )

                results.append(result)

                print(
                    f"Produk: {result['produk_ditemukan']:,} | "
                    f"Loading: "
                    f"{result['waktu_loading_detik']:.4f} detik | "
                    f"Pencarian: "
                    f"{result['waktu_pencarian_detik']:.4f} detik"
                )

                if result["produk_ditemukan"] != 2026:
                    print(
                        "PERINGATAN: Jumlah hasil berbeda "
                        "dari pengujian sebelumnya!"
                    )

        # ==================================
        # SIMPAN HASIL BENCHMARK
        # ==================================

        df_results = pd.DataFrame(results)

        df_results.to_csv(
            OUTPUT_FILE,
            index=False,
            encoding="utf-8-sig"
        )

        # ==================================
        # HITUNG RATA-RATA
        # ==================================

        summary = (
            df_results
            .groupby(["format", "metode"])
            [
                [
                    "waktu_loading_detik",
                    "waktu_pencarian_detik",
                    "total_waktu_detik"
                ]
            ]
            .mean()
            .reset_index()
        )

        print("\n" + "=" * 75)
        print("RATA-RATA HASIL BENCHMARK")
        print("=" * 75)

        print(
            summary.to_string(
                index=False,
                float_format=lambda x: f"{x:.6f}"
            )
        )

        print("\n" + "=" * 60)
        print("BENCHMARK SELESAI!")
        print("=" * 60)

        print("\nFile hasil tersimpan di:")
        print(OUTPUT_FILE)

    finally:
        if spark is not None:
            spark.stop()
            print("\nSpark Session dihentikan.")


if __name__ == "__main__":
    main()
