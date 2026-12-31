
from pathlib import Path
import shutil
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "produk.csv"
PARQUET_PATH = DATA_DIR / "produk.parquet"


def convert_csv_to_parquet():
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"CSV tidak ditemukan: {CSV_PATH}")

    print("Membaca dataset CSV...")
    df = pd.read_csv(CSV_PATH)

    print("CSV berhasil dibaca.")
    print(f"Total data: {len(df):,}")

    # Hapus hasil Parquet sebelumnya
    if PARQUET_PATH.exists():
        if PARQUET_PATH.is_dir():
            shutil.rmtree(PARQUET_PATH)
        else:
            PARQUET_PATH.unlink()

    print("\nMemulai konversi CSV ke Parquet...")

    # Simpan sebagai satu file Parquet
    df.to_parquet(
        PARQUET_PATH,
        engine="pyarrow",
        index=False,
        compression="snappy"
    )

    print("\nKonversi berhasil!")

    csv_size = CSV_PATH.stat().st_size
    parquet_size = PARQUET_PATH.stat().st_size

    print("\nPerbandingan ukuran:")
    print(f"CSV     : {csv_size / (1024 ** 2):.2f} MB")
    print(f"Parquet : {parquet_size / (1024 ** 2):.2f} MB")

    reduction = ((csv_size - parquet_size) / csv_size) * 100
    print(f"Pengurangan ukuran: {reduction:.2f}%")

    parquet_df = pd.read_parquet(PARQUET_PATH)

    print("\nValidasi dataset:")
    print(f"Jumlah data CSV     : {len(df):,}")
    print(f"Jumlah data Parquet : {len(parquet_df):,}")
    print(f"Data kosong Parquet : {parquet_df.isnull().sum().sum()}")

    if len(df) != len(parquet_df):
        raise ValueError("Jumlah data CSV dan Parquet tidak sama.")

    print("\nVALIDASI BERHASIL!")
    print("Lokasi Parquet:", PARQUET_PATH)


if __name__ == "__main__":
    convert_csv_to_parquet()
