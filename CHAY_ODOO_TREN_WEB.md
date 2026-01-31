# 🚀 CHẠY ODOO TRÊN WEB - HƯỚNG DẪN CHI TIẾT

## 📋 YÊU CẦU CÀI ĐẶT

✅ **Đã kiểm tra**
- ✓ Python 3.8+
- ✓ 2 Modules có sẵn (quan_ly_tai_san, mo_rong_phong_hop)
- ✓ Docker & Docker Compose

---

## 🔧 CÁCH 1: CHẠY VỚI DOCKER (⭐ KHUYÊN DÙNG)

### **Bước 1: Tạo File .env**

```bash
# Windows PowerShell - Copy lệnh dưới đây:

$envContent = @"
POSTGRES_DB=odoo_test
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo
PGDATA=/var/lib/postgresql/data/pgdata
ODOO_DB_FILTER=odoo_test
ODOO_DB_HOST=postgres-odoo-base-15-01
ODOO_DB_PORT=5432
"@

Set-Content -Path "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main\.env" -Value $envContent
```

Hoặc tạo file `e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main\.env` với nội dung:
```
POSTGRES_DB=odoo_test
POSTGRES_USER=odoo
POSTGRES_PASSWORD=odoo
PGDATA=/var/lib/postgresql/data/pgdata
```

### **Bước 2: Khởi Động Database**

```bash
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"
docker-compose up -d postgres-odoo-base-15-01
```

**Kiểm tra:**
```bash
docker ps

# Output phải có:
# postgres-odoo-base-15-01    5431:5432
```

### **Bước 3: Tạo Odoo Config**

Tạo file `e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main\odoo.conf` với nội dung:

```ini
[options]
; Database setup
db_host = 127.0.0.1
db_port = 5431
db_user = odoo
db_password = odoo
db_name = odoo_test

; Odoo Server
addons_path = e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main\addons
admin_passwd = admin
xmlrpc_port = 8069
xmlrpc_interface = 0.0.0.0
logfile = False
log_level = info

; Load modules
; init = base,nhan_su,quan_ly_tai_san,mo_rong_phong_hop
update = nhan_su,quan_ly_tai_san,mo_rong_phong_hop
```

### **Bước 4: Chạy Odoo Server**

**PowerShell:**
```powershell
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"
python odoo-bin.py -c odoo.conf -d odoo_test
```

Hoặc đơn giản hơn:
```powershell
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"
python odoo-bin.py `
  --db_host=127.0.0.1 `
  --db_port=5431 `
  --db_user=odoo `
  --db_password=odoo `
  --db_name=odoo_test `
  --addons-path=addons `
  -d odoo_test
```

**Output bình thường:**
```
2026-01-30 ... [INFO] odoo.modules.loading: loading nhan_su
2026-01-30 ... [INFO] odoo.modules.loading: loading quan_ly_tai_san
2026-01-30 ... [INFO] odoo.modules.loading: loading mo_rong_phong_hop
2026-01-30 ... [INFO] odoo.http: Listening on 0.0.0.0:8069
2026-01-30 ... [INFO] odoo.http: Werkzeug server running at http://127.0.0.1:8069
```

---

## 🔧 CÁCH 2: CHẠY LOCAL (KHÔNG DOCKER)

### **Bước 1: Cài Đặt Requirements**

```powershell
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"
pip install -r requirements.txt
```

Nếu lỗi, cài từng cái:
```powershell
pip install Pillow lxml psycopg2-binary python-dateutil python-ldap
```

### **Bước 2: Khởi Động PostgreSQL**

**Nếu có PostgreSQL cài sẵn:**
```powershell
# Windows - Start PostgreSQL service
Start-Service postgresql-x64-*

# Hoặc dùng psql
psql -U postgres
```

**Tạo database:**
```sql
CREATE DATABASE odoo_test;
GRANT ALL PRIVILEGES ON DATABASE odoo_test TO odoo;
```

### **Bước 3: Chạy Odoo**

```powershell
cd "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"
python odoo-bin.py `
  --db_host=localhost `
  --db_port=5432 `
  --db_user=postgres `
  --db_password=your_password `
  --db_name=odoo_test `
  --addons-path=addons
```

---

## 🌐 TRUY CẬP ODOO WEB

### **1. Mở Browser**

```
http://localhost:8069
```

### **2. Đăng Nhập**

```
Email: admin@example.com
Password: admin
```

(Lần đầu tiên Odoo sẽ hỏi tạo user)

### **3. Chọn Database**

Chọn: `odoo_test`

---

## 📦 INSTALL 2 MODULES

### **Cách 1: Tự động (Quick Setup)**

```powershell
# Thêm param này khi chạy:
python odoo-bin.py ... `
  --init=quan_ly_tai_san,mo_rong_phong_hop `
  -d odoo_test
```

### **Cách 2: Tay (Manual - Trong Web UI)**

1. **Vào menu:** Apps → All Apps
   
2. **Tìm & Install:**
   - Search: `quan_ly_tai_san`
   - Click: **Install**
   - Wait for completion ✅

3. **Repeat:**
   - Search: `mo_rong_phong_hop`
   - Click: **Install**
   - Wait for completion ✅

4. **Verify:** 
   - Menu phải có: `Quản Lý Tài Sản` & `Quản Lý Phòng Họp`

---

## ✅ TEST MODULES

### **1. Quản Lý Tài Sản**

**Menu:** `Quản Lý Tài Sản` → `Tài Sản`

**Tạo Loại Tài Sản:**
```
Tài Sản → Loại Tài Sản → Create
  - Mã Loại: MT001
  - Tên Loại: Máy Tính
  - Save
```

**Tạo Tài Sản:**
```
Tài Sản → Danh Sách Tài Sản → Create
  - Mã: TS001
  - Tên: Laptop Dell
  - Loại: Máy Tính
  - Giá: 25000000
  - Ngày Mua: 2024-01-01
  - Save
```

### **2. Quản Lý Phòng Họp**

**Menu:** `Quản Lý Phòng Họp` → `Phòng Họp`

**Tạo Phòng:**
```
Phòng Họp → Danh Sách Phòng → Create
  - Mã: PH001
  - Tên: Phòng Họp A
  - Loại: Họp Lớn
  - Số Chỗ: 20
  - Máy Chiếu: ✓
  - Save
```

**Đặt Phòng:**
```
Đặt & Lịch Họp → Danh Sách Đặt Phòng → Create
  - Mã: DP001
  - Phòng: Phòng Họp A
  - Tiêu Đề: Họp Lập Kế Hoạch
  - Thời Gian: 2024-02-01 09:00 → 10:30
  - Xác Nhận
```

---

## 🐛 TROUBLESHOOTING

### **Error: Cannot connect to database**

```powershell
# Check PostgreSQL running
docker ps

# Nếu không có, khởi động:
docker-compose up -d postgres-odoo-base-15-01
```

### **Error: Module not found**

```powershell
# Thêm addons-path:
python odoo-bin.py ... --addons-path=addons
```

### **Error: Port 8069 already in use**

```powershell
# Dùng port khác:
python odoo-bin.py ... --xmlrpc_port=8070
```

### **Error: ModuleNotFoundError**

```powershell
# Reinstall requirements:
pip install --upgrade -r requirements.txt
```

---

## 📊 QUICK REFERENCE

| Item | Value |
|------|-------|
| **Web URL** | http://localhost:8069 |
| **DB Host** | 127.0.0.1 (Docker) / localhost (Local) |
| **DB Port** | 5431 (Docker) / 5432 (Local) |
| **DB User** | odoo / postgres |
| **DB Name** | odoo_test |
| **Admin User** | admin@example.com |
| **Admin Pass** | admin |
| **Log Level** | info (development) |

---

## 💡 TIPS

1. **Để xem log realtime:**
   ```powershell
   python odoo-bin.py ... --logfile=false
   ```

2. **Để tránh reload modules mỗi lần khởi động:**
   ```powershell
   # Bỏ --update parameter
   ```

3. **Để debug:**
   ```powershell
   python odoo-bin.py ... --log-level=debug
   ```

4. **Để reset database:**
   ```powershell
   docker-compose down -v
   docker-compose up -d postgres-odoo-base-15-01
   # Tạo lại database
   ```

---

## 🎯 EXPECTED RESULT

✅ **Khi chạy thành công:**
- [ ] PostgreSQL running ✓
- [ ] Odoo server started ✓
- [ ] Port 8069 listening ✓
- [ ] Browser: http://localhost:8069 ✓
- [ ] Login thành công ✓
- [ ] 2 modules install được ✓
- [ ] Menu Quản Lý Tài Sản hiện ✓
- [ ] Menu Quản Lý Phòng Họp hiện ✓

---

**🚀 Sẵn sàng chạy chưa?**

Chọn 1 trong 2:
- **Docker** (dễ hơn, khuyên dùng)
- **Local** (cần PostgreSQL cài sẵn)

Chạy lệnh đầu tiên từ bước 1! 🎉
