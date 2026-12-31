
from pyspark.sql import DataFrame as SparkDataFrame
from pyspark.sql import functions as F
import pandas as pd


def search_product(df, keyword=None):
    """
    Mencari produk berdasarkan nama produk.
    Mendukung Pandas dan PySpark DataFrame.
    Pencarian tidak membedakan huruf besar dan kecil.
    """
    if keyword is None or not keyword.strip():
        return df

    if "nama_produk" not in df.columns:
        raise ValueError("Kolom nama_produk tidak ditemukan.")

    keyword = keyword.strip()

    if isinstance(df, pd.DataFrame):
        return df[
            df["nama_produk"]
            .fillna("")
            .astype(str)
            .str.contains(keyword, case=False, regex=False)
        ]

    elif isinstance(df, SparkDataFrame):
        return df.filter(
            F.lower(F.col("nama_produk")).contains(
                keyword.lower()
            )
        )

    else:
        raise TypeError("Tipe DataFrame tidak didukung.")


def filter_product(df, category=None, province=None):
    """
    Memfilter produk berdasarkan kategori dan provinsi.
    Mendukung Pandas dan PySpark DataFrame.
    """

    if category and category.strip():
        if "kategori" not in df.columns:
            raise ValueError("Kolom kategori tidak ditemukan.")

        if isinstance(df, pd.DataFrame):
            df = df[
                df["kategori"]
                .fillna("")
                .astype(str)
                .str.strip()
                .str.lower()
                == category.strip().lower()
            ]

        elif isinstance(df, SparkDataFrame):
            df = df.filter(
                F.lower(F.trim(F.col("kategori"))) ==
                category.strip().lower()
            )

    if province and province.strip():
        if "provinsi" not in df.columns:
            raise ValueError("Kolom provinsi tidak ditemukan.")

        if isinstance(df, pd.DataFrame):
            df = df[
                df["provinsi"]
                .fillna("")
                .astype(str)
                .str.strip()
                .str.lower()
                == province.strip().lower()
            ]

        elif isinstance(df, SparkDataFrame):
            df = df.filter(
                F.lower(F.trim(F.col("provinsi"))) ==
                province.strip().lower()
            )

    if not isinstance(df, (pd.DataFrame, SparkDataFrame)):
        raise TypeError("Tipe DataFrame tidak didukung.")

    return df


def search_and_filter(
    df,
    keyword=None,
    category=None,
    province=None
):
    """
    Menggabungkan pencarian nama produk
    dan filter kategori serta provinsi.
    """

    df = search_product(df, keyword)

    df = filter_product(
        df,
        category=category,
        province=province
    )

    return df
