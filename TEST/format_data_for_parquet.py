#    path_file = r"E:\STUDY\PYTHON\files\test\data_test.parquet"

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from decimal import Decimal

def csv_to_parquet():
    csv_file = 'abc.csv'
    parquet_file = r"E:\STUDY\PYTHON\files\test\data_test.parquet"
    print(f"Đang đọc file CSV")

    # Đọc CSV (toàn bộ dưới dạng string để kiểm soát ép kiểu)
    df = pd.read_csv(csv_file, dtype=str)

    # Chuyển kiểu dữ liệu
    df["PHIBH_VND"] = df["PHIBH_VND"].apply(lambda x: Decimal(str(x)) if pd.notna(x) and x != 'NULL' else None)
    df["SI_VND"] = df["SI_VND"].apply(lambda x: Decimal(str(x)) if pd.notna(x) and x != 'NULL' else None)
    df["TY_LE_QS"] = df["TY_LE_QS"].astype(int)

    # Chuyển datetime
    date_cols = ["ACC_MONTH", "NGAY_THANH_TOAN_PHIBH", "NGAY_CAPDON"]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    # Định nghĩa schema Parquet chuẩn AWS Glue
    schema = pa.schema([
        ("POLICY_PREM_SUM_ID", pa.string()),
        ("PHONG", pa.string()),
        ("SO_DON", pa.string()),
        ("ACC_MONTH", pa.timestamp('ms')),
        ("NGAY_THANH_TOAN_PHIBH", pa.timestamp('ms')),
        ("PHIBH_VND", pa.decimal128(28, 8)),
        ("NGAY_CAPDON", pa.timestamp('ms')),
        ("SI_VND", pa.decimal128(28, 8)),
        ("TY_LE_QS", pa.int32()),
    ])

    # Tạo bảng Arrow
    table = pa.Table.from_pandas(df, schema=schema, preserve_index=False)

    # Ghi ra Parquet
    pq.write_table(
        table,
        parquet_file,
        compression='snappy',
        coerce_timestamps='ms',
        allow_truncated_timestamps=True
    )

    print(f"✅ Đã ghi file Parquet thành công: {parquet_file}")

    # 🧩 Kiểm tra lại schema và vài dòng dữ liệu
    print("\n📋 Kiểm tra schema và 5 dòng đầu tiên:")
    parquet_table = pq.read_table(parquet_file)
    print(parquet_table.schema)
    print(parquet_table.to_pandas().head())

if __name__ == "__main__":
    csv_to_parquet()

