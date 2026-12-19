# Lab 01 · Spark local và khảo sát Bike Sharing

Trong gói có báo cáo Word chỉnh sửa được và báo cáo PDF nháp tại `reports/lab1/`.
Không nộp bản nháp khi các mục [điền sau khi chạy] và ảnh minh chứng chưa được thay thế.

## Chạy trên Windows
1. Giải nén vào một đường dẫn không dấu, ví dụ `D:\ADM_Labs\Lab01`.
2. Cài Python 3.11 x64 và JDK 17. Đặt `JAVA_HOME` tới thư mục JDK (không có `bin`) và mở lại PowerShell.
3. Mở PowerShell tại thư mục có README và chạy:
   ```powershell
   powershell -NoProfile -File .\run_lab1.ps1
   ```
   Thêm `-WithE1` ở cuối để đo mở rộng E1. Ghi thời gian cài bằng đồng hồ; script in cấu hình máy để chụp ảnh.
4. Chụp ảnh **thật** của terminal (Java, Python, PySpark, JAVA_HOME; smoke trước/sau; explore; E2 nếu nộp) và thư mục có venv. Lấy ảnh Spark UI nếu kịp, không bắt buộc. Che thông tin nhạy cảm trước khi nộp, không che lỗi. Script lưu stdout và JSON/CSV thật ở `reports/lab1/evidence/`; nếu có lỗi, lưu và ghi lại nguyên nhân/cách xử lý.
5. Sau khi chạy, điền kết quả thực vào Word, gắn ảnh, xuất PDF tên `ADM_<MãHV>_Lab01.pdf`. Thực hiện commit cá nhân và tạo tag `lab01`. Nộp lên LMS kèm URL repo, tag và SHA đầy đủ. Không có repo nào được tạo hay công khai thay bạn.

Nếu chính sách PowerShell chặn script, chạy từng lệnh dưới đây, không cần thay đổi chính sách:
```powershell
py -3.11 --version
java -version
$env:JAVA_HOME
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -c "import pyspark; print(pyspark.__version__)"
.\.venv\Scripts\python.exe scripts\lab1_smoke.py
.\.venv\Scripts\python.exe scripts\lab1_smoke.py --groups 10
.\.venv\Scripts\python.exe scripts\lab1_explore.py
.\.venv\Scripts\python.exe scripts\lab1_e2.py
```
JSON mặc định nằm tại `reports/lab1_environment.json`; JSON thử 10 nhóm ở `reports/lab1_environment_10.json`. Chép cả hai vào thư mục minh chứng nếu chạy từng lệnh.

## Đối chiếu và giới hạn
- Spark 3.5.10 theo requirements, `local[2]`. Smoke kỳ vọng 5 × 2.000; phép thử 10 × 1.000; tổng cả hai là 10.000.
- `scripts/lab1_reference.py` đọc CSV độc lập: 17.544 dòng, 17 cột. `reference_python.json` và biểu đồ E2 tham chiếu **không phải log Spark**. Xem nguồn/giấy phép tại `data/PROVENANCE.md`.
- E1 cố định 4 input partition, warm-up 1 lần, lấy trung vị 3 lần đã đo cho từng master. Sau khi chạy cả hai cấu hình, chạy `python scripts/lab1_e1_chart.py` bằng Python của venv để tạo biểu đồ SVG.
- Starter gốc: cấu hình chung, bộ sinh dữ liệu, smoke ban đầu, scripts Lab 2–4. AI hỗ trợ: tùy chọn `--groups`, mã khảo sát/kiểm chứng/mở rộng, script chạy và bản thảo. Học viên bổ sung việc đã tự làm và xác nhận số liệu tại máy.
- Không commit venv, cache, token hay thư mục dữ liệu sinh nặng. Kiểm tra quyền phân phối trước khi công khai dữ liệu; nếu chưa rõ, loại CSV khỏi commit và dùng generator để tái tạo. Theo PDF, repo cần public; nếu trường yêu cầu khác, xác nhận với giảng viên trước khi công khai.

## Tái tạo dữ liệu sau khi clone
Sau khi tạo .venv và trước khi chạy bài, tạo CSV mô phỏng bằng:
    .\.venv\Scripts\python.exe scripts\generate_data.py
