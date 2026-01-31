# 🚀 HƯỚNG DẪN CHẠY THỬ MODULES

## 📋 YÊU CẦU

- Docker & Docker Compose
- PostgreSQL (hoặc dùng Docker)
- Python 3.8+
- Odoo 15
- Git

---

## ⚡ CÁCH 1: Chạy Với Docker (Khuyến Nghị)

### Bước 1: Chuẩn Bị

```bash
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"

# Tạo file .env nếu chưa có
cat > .env << EOF
POSTGRES_DB=odoo_test
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo
PGDATA=/var/lib/postgresql/data/pgdata
EOF
```

### Bước 2: Khởi Động Database

```bash
# Chỉ khởi động PostgreSQL
docker-compose up -d postgres-odoo-base-15-01

# Kiểm tra
docker-compose ps
```

### Bước 3: Chạy Odoo

```bash
# Chọn 1 trong 2 cách:

# CÁCH A: Chạy Odoo từ host machine
python odoo-bin.py -c odoo.conf.template \
  --db_host=localhost \
  --db_port=5431 \
  --db_user=odoo \
  --db_password=odoo \
  --db_name=odoo_test \
  --addons-path=addons \
  -d odoo_test

# CÁCH B: Chạy Odoo trong Docker (nếu có Dockerfile)
docker-compose up -d
```

### Bước 4: Truy Cập

```
Mở browser: http://localhost:8069
Username: admin
Password: admin
```

---

## ⚡ CÁCH 2: Chạy Local (Không Docker)

### Bước 1: Cài Đặt Dependencies

```bash
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"

# Cài requirements
pip install -r requirements.txt
```

### Bước 2: Khởi Động PostgreSQL

```bash
# Linux/Mac
postgres

# Windows (nếu có)
psql -U postgres
```

### Bước 3: Tạo Database

```bash
psql -U postgres -c "CREATE DATABASE odoo_test;"
```

### Bước 4: Chạy Odoo

```bash
python odoo-bin.py \
  --db_host=localhost \
  --db_port=5432 \
  --db_user=postgres \
  --db_password=your_password \
  --db_name=odoo_test \
  --addons-path=addons \
  -d odoo_test
```

---

## ✅ KẦN TEST MODULES

### 1️⃣ Truy Cập Apps

1. Đăng nhập vào Odoo
2. Vào **Apps** menu
3. Tìm kiếm modules:
   - "quan_ly_tai_san"
   - "mo_rong_phong_hop"
4. Click **Install**

### 2️⃣ Test quan_ly_tai_san (Quản Lý Tài Sản)

**A. Tạo Loại Tài Sản:**
```
Menu: Quản Lý Tài Sản → Tài Sản → Loại Tài Sản
Click: Create
  - Mã Loại: MT001
  - Tên Loại: Máy Tính
  - Mô Tả: Các thiết bị máy tính
  - Tiêu Chuẩn: CPU i5+, RAM 8GB+
Click: Save
```

**B. Tạo Tài Sản:**
```
Menu: Quản Lý Tài Sản → Tài Sản → Danh Sách Tài Sản
Click: Create
  - Mã Tài Sản: TS001
  - Tên Tài Sản: Laptop Dell
  - Loại Tài Sản: Máy Tính
  - Giá Trị Ban Đầu: 25000000
  - Tiền Tệ: VND
  - Ngày Mua: 2024-01-01
  - Hãng Sản Xuất: Dell
  - Mô Tả: Laptop công ty
Click: Save & Draft → Đang Sử Dụng
```

**C. Cấp Phát Tài Sản:**
```
Menu: Quản Lý Tài Sản → Phân Bổ & Cấp Phát → Phân Bổ Tài Sản
Click: Create
  - Mã Phân Bổ: PB001
  - Tài Sản: Laptop Dell
  - Nhân Viên: [Chọn nhân viên]
  - Ngày Cấp Phát: 2024-02-01
  - Lý Do Cấp Phát: Cấp cho nhân viên phòng IT
Click: Save
```

**D. Ghi Nhận Lịch Sử Bảo Trì:**
```
Menu: Quản Lý Tài Sản → Lịch Sử & Bảo Trì → Lịch Sử Tài Sản
Click: Create
  - Mã Lịch Sử: LS001
  - Tài Sản: Laptop Dell
  - Loại Hoạt Động: Bảo Trì
  - Ngày Tạo: 2024-02-15
  - Mô Tả: Vệ sinh và kiểm tra phần cứng
  - Kết Quả: Thành Công
Click: Save
```

### 3️⃣ Test mo_rong_phong_hop (Quản Lý Phòng Họp)

**A. Tạo Phòng Họp:**
```
Menu: Quản Lý Phòng Họp → Phòng Họp → Danh Sách Phòng
Click: Create
  - Mã Phòng: PH001
  - Tên Phòng: Phòng Họp A
  - Loại Phòng: Họp Lớn
  - Số Chỗ Ngồi: 20
  - Kích Thước: 60
  - Có Máy Chiếu: Yes
  - Có WiFi: Yes
  - Có Điều Hòa: Yes
  - Vị Trí: Tầng 1, Phía Đông
Click: Save
```

**B. Thêm Thiết Bị Phòng:**
```
Từ form Phòng Họp → Tab Thiết Bị
Click: Add Line
  - Mã Thiết Bị: TB001
  - Tên Thiết Bị: Máy Chiếu Sony
  - Loại: Máy Chiếu
  - Hãng: Sony
  - Trạng Thái: Tốt
Click: Save
```

**C. Đặt Phòng Họp:**
```
Menu: Quản Lý Phòng Họp → Đặt & Lịch Họp → Danh Sách Đặt Phòng
Click: Create
  - Mã Đặt Phòng: DP001
  - Phòng Họp: Phòng Họp A
  - Tiêu Đề Họp: Họp Lập Kế Hoạch Q1
  - Thời Gian Bắt Đầu: 2024-02-01 09:00
  - Thời Gian Kết Thúc: 2024-02-01 10:30
  - Loại Họp: Họp Ban
  - Nhân Viên Tổ Chức: [Chọn nhân viên]
Click: Save
Click: Xác Nhận (sẽ tạo Calendar Event)
```

**D. Xem Lịch Họp (Calendar):**
```
Menu: Quản Lý Phòng Họp → Đặt & Lịch Họp → Lịch Họp (Calendar)
Xem lịch các cuộc họp được đặt
Click trên event để xem chi tiết
```

---

## 🔍 KIỂM TRA CÁC VALIDATION RULES

### Test quan_ly_tai_san:

1. **Mã Tài Sản Unique:**
   - Tạo 2 tài sản với mã giống nhau → Lỗi ✅

2. **Ngày Mua ≤ Ngày Tạo:**
   - Ngày Mua > Ngày Tạo → Lỗi ✅

3. **Trạng Thái Chuyển Đổi:**
   - Click "Đang Sử Dụng" → Trạng thái thay đổi ✅

### Test mo_rong_phong_hop:

1. **Xung Đột Lịch:**
   - Đặt 2 phòng giống nhau cùng thời gian → Lỗi ✅

2. **Thời Gian Hợp Lệ:**
   - Thời gian bắt đầu > thời gian kết thúc → Lỗi ✅

3. **Calendar Event Auto-Create:**
   - Xác nhận đặt phòng → Tự động tạo Calendar Event ✅

4. **Danh Sách Tham Dự:**
   - Thêm nhân viên vào danh sách tham dự ✅

---

## 📊 KIỂM TRA DATABASE

### View Tables

```sql
-- Tài Sản
SELECT * FROM loai_tai_san;
SELECT * FROM tai_san;
SELECT * FROM phan_bo_tai_san;
SELECT * FROM lich_su_tai_san;

-- Phòng Họp
SELECT * FROM phong_hop;
SELECT * FROM thiet_bi_phong;
SELECT * FROM dat_phong;
```

### Check Relationships

```sql
-- Nhân viên hiện tại sử dụng tài sản
SELECT ts.ten_tai_san, nv.ho_va_ten 
FROM tai_san ts
LEFT JOIN nhan_vien nv ON ts.nhan_vien_hien_tai_id = nv.id;

-- Danh sách đặt phòng trong tháng
SELECT dp.tieu_de_hop, ph.ten_phong, dp.ngay_bat_dau
FROM dat_phong dp
JOIN phong_hop ph ON dp.phong_hop_id = ph.id
WHERE MONTH(dp.ngay_bat_dau) = 2;
```

---

## 🐛 TROUBLESHOOTING

### Module không hiện

```bash
# 1. Update modules list
python odoo-bin.py -c odoo.conf.template -d odoo_test --update=all

# 2. Đảm bảo modules ở đúng thư mục
ls addons/quan_ly_tai_san/
ls addons/mo_rong_phong_hop/
```

### Lỗi Import

```bash
# Kiểm tra Python path
echo $PYTHONPATH

# Cài lại dependencies
pip install --upgrade -r requirements.txt
```

### Database Error

```bash
# Reset database (mất dữ liệu)
dropdb odoo_test
createdb odoo_test

# Restart Odoo
python odoo-bin.py -c odoo.conf.template -d odoo_test
```

---

## 📝 LOG FILES

```bash
# Xem log
tail -f /tmp/odoo_test.log

# Hoặc trong terminal Odoo output
# Tìm dòng: [quan_ly_tai_san] Loading...
```

---

## ✨ CHÚC MỪNG!

Nếu bạn thấy:
- ✅ Modules xuất hiện trong Apps
- ✅ Có thể tạo dữ liệu
- ✅ Validation hoạt động
- ✅ Calendar Event tự động tạo
- ✅ Không có lỗi trong logs

**→ Modules hoạt động bình thường! 🎉**

---

**Cần giúp gì thêm?**
- Cấu hình CI/CD
- Viết unit tests
- Cải thiện performance
- Thêm features mới
