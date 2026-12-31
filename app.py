import time

import pandas as pd
import streamlit as st

from backend.data_loader import load_data
from backend.spark_processor import create_spark_session, load_spark_data
from backend.search_engine import search_and_filter

from frontend.ui_components import (
    apply_design,
    render_header,
    render_sidebar,
    render_dataset_overview,
    render_search_form,
    render_search_results,
    render_benchmark,
    render_footer,
)


st.set_page_config(
    page_title="Product Search",
    page_icon="P",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =========================================================
# DATA CACHE
# =========================================================

@st.cache_data(show_spinner="Memuat dataset...")
def get_pandas_data(data_format):
    return load_data(data_format)


@st.cache_resource
def get_spark():
    return create_spark_session()


@st.cache_resource(show_spinner="Memuat dataset dengan PySpark...")
def get_spark_data(data_format):
    spark = get_spark()
    df = load_spark_data(spark, data_format)
    total_rows = df.count()
    return df, total_rows


def load_selected_data(data_format, engine):
    start_time = time.perf_counter()

    if engine == "Pandas":
        df = get_pandas_data(data_format)
        total_data = len(df)
    else:
        df, total_data = get_spark_data(data_format)

    elapsed = time.perf_counter() - start_time
    return df, total_data, elapsed


def process_search(df, engine, keyword, category, province):
    selected_category = None if category == "Semua" else category
    selected_province = None if province == "Semua" else province

    start_time = time.perf_counter()

    result = search_and_filter(
        df,
        keyword=keyword,
        category=selected_category,
        province=selected_province,
    )

    if engine == "Pandas":
        total_result = len(result)
        display_data = result.head(100)
    else:
        total_result = result.count()
        rows = result.limit(100).collect()
        display_data = pd.DataFrame(
            [row.asDict(recursive=True) for row in rows],
            columns=result.columns,
        )

    elapsed = time.perf_counter() - start_time
    return display_data, total_result, elapsed


def main():
    apply_design()

    data_format, engine = render_sidebar()
    render_header()

    try:
        df, total_data, load_time = load_selected_data(
            data_format,
            engine,
        )
    except Exception as error:
        st.error(f"Gagal memuat dataset: {error}")
        st.stop()

    render_dataset_overview(
        total_data=total_data,
        total_columns=len(df.columns),
        data_format=data_format,
        engine=engine,
        load_time=load_time,
    )

    keyword, category, province, submitted = render_search_form()

    if submitted:
        try:
            display_data, total_result, search_time = process_search(
                df,
                engine,
                keyword,
                category,
                province,
            )
            render_search_results(
                display_data,
                total_result,
                search_time,
            )
        except Exception as error:
            st.error(f"Terjadi kesalahan saat pencarian: {error}")

    try:
        render_benchmark()
    except FileNotFoundError:
        st.info(
            "Hasil benchmark belum tersedia. "
            "Jalankan benchmarking/benchmark.py terlebih dahulu."
        )
    except Exception as error:
        st.warning(f"Visualisasi benchmark gagal dimuat: {error}")

    render_footer()


if __name__ == "__main__":
    main()
