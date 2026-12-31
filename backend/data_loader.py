
from pathlib import Path
import pandas as pd

# Lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "produk.csv"
PARQUET_PATH = DATA_DIR / "produk.parquet"


def normalize_columns(df):
    """
    Menyeragamkan nama kolom agar mudah digunakan.
    Contoh: Nama Produk menjadi nama_produk.
    """
    df = df.copy()

    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    return df


def load_data(data_format="csv"):
    """
    Membaca dataset produk dari CSV atau Parquet.

    Parameter:
        data_format: 'csv' atau 'parquet'

    Return:
        DataFrame Pandas
    """
    data_format = data_format.lower().strip()

    if data_format == "csv":
        if not CSV_PATH.is_file():
            raise FileNotFoundError(
                f"Dataset CSV tidak ditemukan: {CSV_PATH}"
            )

        df = pd.read_csv(CSV_PATH)

    elif data_format == "parquet":
        if not PARQUET_PATH.exists():
            raise FileNotFoundError(
                f"Dataset Parquet tidak ditemukan: {PARQUET_PATH}"
            )

        df = pd.read_parquet(PARQUET_PATH)

    else:
        raise ValueError(
            "Format data harus 'csv' atau 'parquet'."
        )

    return normalize_columns(df)


def get_data_info(df):
    """
    Mengambil informasi dasar dataset.
    """
    return {
        "total_produk": len(df),
        "jumlah_kolom": len(df.columns),
        "nama_kolom": df.columns.tolist(),
        "data_kosong": int(df.isnull().sum().sum())
    }
