# Dự đoán Toa Thuốc sử dụng AI

## 1. Yêu cầu và Mô tả bài toán
Sử dụng công nghệ AI để dự đoán toa thuốc dựa vào các thông số đầu vào, bao gồm:

- Vùng địa lý (tỉnh thành) - dữ liệu này có ảnh hưởng đến danh sách thuốc đi kèm.

- Độ tuổi của bệnh nhân.

- Giới tính bệnh nhân.

- Mã bệnh (3 ký tự của bệnh).

- Dựa vào bộ bốn thông số trên, hệ thống sẽ đưa ra một toa thuốc dựa trên các toa thuốc thực tế đã được bác sĩ sử dụng, chọn lọc các loại thuốc có tần suất xuất hiện nhiều nhất trong các đơn thuốc hiện có.

**Dữ liệu**
*Dữ liệu đã được đơn giản hóa nhóm lập trình có thể phát triển và theo dõi dễ dàng hơn trong folder Data_preprocess*
*Mọi người có thể xem file phân tích và trực quan hóa dữ liệu trong file EDA_medical_drugs.ipynb*

## 2. Cách thức hoạt động
Hệ thống sẽ thực hiện các bước sau:

1. Tiếp nhận đầu vào bao gồm vùng địa lý, độ tuổi, giới tính và mã bệnh.

2. Truy xuất dữ liệu lịch sử để xác định các toa thuốc đã được kê đơn cho nhóm bệnh nhân có cùng thông số.

3. Thống kê tần suất xuất hiện của từng loại thuốc trong các toa thuốc tương tự.

4. Lọc ra danh sách thuốc phổ biến nhất và đề xuất toa thuốc gợi ý.

Ví dụ minh họa:

Đối với bệnh nhân nữ, 45-65 tuổi, mắc bệnh tiểu đường (mã bệnh I10) tại miền Nam:

- Amdepin Duo 5mg + 10mg (viên): Xuất hiện trong 90 toa.

- ISAIAS 600mg (viên): Xuất hiện trong 80 toa.

- Gumas 800mg + 400mg + 80mg (gói): Xuất hiện trong 70 toa.

- Caldihasan: Xuất hiện trong 60 toa.

- Esomeprazol 20mg: Xuất hiện trong 60 toa.

- Flunarizine 5mg: Xuất hiện trong 40 toa.

→ Hệ thống sẽ chọn 6 loại thuốc phổ biến nhất để đề xuất toa thuốc.

## 3. Hạn chế và Hướng phát triển

- Giai đoạn hiện tại (Phase 1) chỉ tập trung vào việc thống kê và đề xuất dựa trên tần suất sử dụng thuốc, chưa xét đến các yếu tố chuyên môn y khoa như:

    - Loại bỏ thuốc có tác dụng tương kháng.

    - Bổ sung thuốc bổ trợ, thực phẩm chức năng.

- Ở giai đoạn tiếp theo (Phase 2), hệ thống sẽ kết hợp thêm các quy tắc chuyên môn để tối ưu hóa danh sách thuốc đề xuất, giúp đảm bảo tính chính xác và an toàn khi sử dụng.

## 4. Kết luận
Đây là bước đầu tiên trong việc ứng dụng AI vào hỗ trợ dự đoán toa thuốc. Mục tiêu chính là hiểu rõ cách AI phân tích dữ liệu và gợi ý quyết định, từ đó phát triển hệ thống chính xác hơn trong tương lai.

## 5. Cấu trúc thư mục code
```
── PRECRIPTION_AI/
   │── Data/                  # Chứa dữ liệu đầu vào
   │── modules/               # Chứa các module phụ
   │   │── config.py          # Cấu hình API và biến môi trường
   │   │── chatbot.py         # Xử lý logic chatbot
   │   │── visualization.py   # Trực quan hóa dữ liệu bằng biểu đồ
   │── main.py                # File chính để chạy ứng dụng
   │── requirements.txt       # Danh sách thư viện cần thiết
   │── .gitignore             # Bỏ qua các file không cần đẩy lên Git
```

## 6. Cài đặt
1️⃣ Clone repository
```
git clone https://github.com/your-repo/PRECRIPTION_AI.git
cd PRECRIPTION_AI
```

2️⃣ Tạo môi trường ảo (khuyến khích)
```
python -m venv venv
source venv/bin/activate  # (Linux/Mac)
venv\Scripts\activate     # (Windows)
```

3️⃣ Cài đặt thư viện
```
pip install -r requirements.txt
```

🚀 Chạy ứng dụng (Local - Streamlit)
```
streamlit run main.py
```

🛠 Công nghệ sử dụng
- 🧠 OpenAI GPT-4o-mini - Xử lý câu hỏi về đơn thuốc
- 📌 LlamaIndex - Lưu trữ và tìm kiếm tài liệu
- 📊 Matplotlib & Seaborn - Trực quan hóa dữ liệu y khoa
- 🌍 Streamlit - Tạo giao diện người dùng