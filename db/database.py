import pandas as pd
from pymongo import MongoClient

# Đọc dữ liệu từ tệp Excel
df = pd.read_excel('./Data/Data_preprocess/data_preprocess.xlsx', engine="openpyxl")

# Chuyển đổi DataFrame thành danh sách các từ điển
data = df.to_dict(orient='records')

# Kết nối đến MongoDB
client = MongoClient('mongodb://localhost:27017/')

db = client['Medical_drugs_v2']
collection = db['Medicine']

# Chèn dữ liệu vào collection
collection.insert_many(data)

print("Đã chèn dữ liệu thành công vào MongoDB!")
