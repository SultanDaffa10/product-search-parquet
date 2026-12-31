
from pathlib import Path
import numpy as np
import pandas as pd

# Konfigurasi lokasi proyek
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CSV_PATH = DATA_DIR / "produk.csv"

# Konfigurasi dataset
TOTAL_DATA = 1_000_000
CHUNK_SIZE = 100_000
SEED = 42

# Data kategori dan nama produk
PRODUCTS = {
    "Elektronik": [
        "Laptop", "Smartphone", "Tablet", "Monitor",
        "Keyboard", "Mouse", "Headset", "Printer"
    ],
    "Fashion": [
        "Kemeja", "Celana Jeans", "Jaket", "Kaos",
        "Sepatu", "Tas", "Topi", "Jam Tangan"
    ],
    "Makanan": [
        "Beras", "Minyak Goreng", "Gula", "Tepung",
        "Kopi", "Teh", "Susu", "Mie Instan"
    ],
    "Peralatan Rumah": [
        "Kipas Angin", "Rice Cooker", "Blender",
        "Setrika", "Dispenser", "Lampu LED",
        "Rak Buku", "Kompor Gas"
    ],
    "Kesehatan": [
        "Vitamin", "Masker", "Termometer",
        "Hand Sanitizer", "Kotak P3K",
        "Suplemen", "Perban", "Alat Tensi"
    ],
    "Olahraga": [
        "Bola Sepak", "Raket Badminton", "Dumbbell",
        "Matras Yoga", "Sepeda", "Jersey",
        "Sepatu Lari", "Skipping Rope"
    ]
}

PROVINCES = [
    "Jawa Barat",
    "DKI Jakarta",
    "Jawa Tengah",
    "Jawa Timur",
    "Banten",
    "DI Yogyakarta",
    "Sumatera Utara",
    "Bali",
    "Sulawesi Selatan",
    "Kalimantan Timur"
]


def generate_dataset():
    """
    Membuat dataset produk sintetis dalam jumlah besar.
    Data dibuat bertahap agar penggunaan RAM lebih terkendali.
    """

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    rng = np.random.default_rng(SEED)

    categories = list(PRODUCTS.keys())

    # Hapus CSV lama agar tidak terjadi penumpukan data
    if CSV_PATH.exists():
        CSV_PATH.unlink()

    print("Mulai membuat dataset produk...")
    print(f"Target jumlah data: {TOTAL_DATA:,} baris")

    generated = 0

    while generated < TOTAL_DATA:
        current_size = min(
            CHUNK_SIZE,
            TOTAL_DATA - generated
        )

        category_data = rng.choice(
            categories,
            size=current_size
        )

        product_names = np.empty(
            current_size,
            dtype=object
        )

        for category, names in PRODUCTS.items():
            mask = category_data == category
            count = mask.sum()

            if count > 0:
                product_names[mask] = rng.choice(
                    names,
                    size=count
                )

        product_data = pd.DataFrame({
            "id_produk": [
                f"PRD{i:07d}"
                for i in range(
                    generated + 1,
                    generated + current_size + 1
                )
            ],
            "nama_produk": product_names,
            "kategori": category_data,
            "provinsi": rng.choice(
                PROVINCES,
                size=current_size
            ),
            "harga": rng.integers(
                5000,
                10000000,
                size=current_size
            )
        })

        product_data.to_csv(
            CSV_PATH,
            mode="a",
            index=False,
            header=(generated == 0),
            encoding="utf-8"
        )

        generated += current_size

        print(
            f"Berhasil membuat {generated:,} "
            f"dari {TOTAL_DATA:,} data"
        )

    print("\nDataset berhasil dibuat!")
    print(f"Lokasi: {CSV_PATH}")

    # Pemeriksaan hasil dataset
    df = pd.read_csv(CSV_PATH)

    print("\nInformasi dataset:")
    print(f"Jumlah baris : {len(df):,}")
    print(f"Jumlah kolom : {len(df.columns)}")
    print(f"Data kosong  : {df.isnull().sum().sum()}")

    print("\nContoh data:")
    print(df.head())


if __name__ == "__main__":
    generate_dataset()
