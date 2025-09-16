import pandas as pd

# Tạo DataFrame mẫu
data = {
    "id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"],
    "score": [90.5, 82.0, 77.5]
}
df = pd.DataFrame(data)

# Ghi ra file Parquet
df.to_parquet("sample.parquet", index=False)
print("Đã tạo xong file sample.parquet")