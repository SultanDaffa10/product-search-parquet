
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql import DataFrame

# Lokasi folder utama proyek
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "produk.csv"
PARQUET_PATH = DATA_DIR / "produk.parquet"


def create_spark_session():
    """
    Membuat Spark Session untuk pemrosesan data paralel.
    """

    spark = (
        SparkSession.builder
        .appName("ProductSearchParquet")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    return spark


def load_spark_data(spark, data_format="csv"):
    """
    Membaca dataset menggunakan PySpark.

    Parameter:
        spark: Spark Session
        data_format: 'csv' atau 'parquet'

    Return:
        Spark DataFrame
    """

    data_format = data_format.lower().strip()

    if data_format == "csv":
        if not CSV_PATH.is_file():
            raise FileNotFoundError(
                f"Dataset CSV tidak ditemukan: {CSV_PATH}"
            )

        df = (
            spark.read
            .option("header", True)
            .option("inferSchema", True)
            .csv(str(CSV_PATH))
        )

    elif data_format == "parquet":
        if not PARQUET_PATH.exists():
            raise FileNotFoundError(
                f"Dataset Parquet tidak ditemukan: {PARQUET_PATH}"
            )

        df = spark.read.parquet(str(PARQUET_PATH))

    else:
        raise ValueError(
            "Format data harus 'csv' atau 'parquet'."
        )

    return df


def process_data(df, num_partitions=None):
    """
    Mengatur jumlah partisi untuk pemrosesan paralel.
    """

    if num_partitions is not None:
        if num_partitions < 1:
            raise ValueError(
                "Jumlah partisi minimal adalah 1."
            )

        df = df.repartition(num_partitions)

    return df


def get_processing_info(df):
    """
    Mengambil informasi pemrosesan Spark.
    """

    return {
        "total_data": df.count(),
        "jumlah_partisi": df.rdd.getNumPartitions(),
        "nama_kolom": df.columns
    }
