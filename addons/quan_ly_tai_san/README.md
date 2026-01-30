# Quản Lý Tài Sản & Phòng Họp - Module Odoo 15

## 📦 Giới Thiệu

Dự án này phát triển 2 module mới cho Odoo 15:

1. **quan_ly_tai_san** - Quản Lý Tài Sản
2. **mo_rong_phong_hop** - Mở Rộng Phòng Họp

Các module này tích hợp với module **nhan_su** (Nhân Sự) để quản lý tài sản và phòng họp của công ty.

---

## 🎯 Chức Năng

### 1. Module: quan_ly_tai_san (Quản Lý Tài Sản)

**Models:**
- **loai_tai_san**: Loại/Danh mục tài sản
- **tai_san**: Tài sản cụ thể (máy, bàn, ghế, v.v.)
- **phan_bo_tai_san**: Phân bổ/cấp phát tài sản cho nhân viên
- **lich_su_tai_san**: Lịch sử bảo trì/sửa chữa tài sản

**Tính Năng:**
- ✅ Tạo & quản lý loại tài sản
- ✅ Quản lý danh sách tài sản (máy móc, thiết bị, nội thất...)
- ✅ Cấp phát tài sản cho nhân viên (One2many relationship)
- ✅ Theo dõi nhân viên hiện tại sử dụng tài sản (computed field)
- ✅ Ghi chép lịch sử bảo trì & sửa chữa
- ✅ Tính toán giá trị hiện tại
- ✅ Trang thái tài sản (Mới, Đang Sử Dụng, Bảo Trì, Hủy)
- ✅ Hỗ trợ bảo hiểm tài sản
- ✅ Validation & constraints

---

### 2. Module: mo_rong_phong_hop (Quản Lý Phòng Họp)

**Models:**
- **phong_hop**: Phòng họp
- **thiet_bi_phong**: Thiết bị trong phòng
- **dat_phong**: Đặt/Lịch sử đặt phòng họp

**Tính Năng:**
- ✅ Quản lý danh sách phòng họp
- ✅ Quản lý thiết bị trong phòng (tích hợp với tài sản)
- ✅ Đặt phòng họp (phòng + thời gian)
- ✅ Kiểm tra xung đột đặt phòng (validation)
- ✅ Tự động tạo Calendar Event khi xác nhận
- ✅ Quản lý danh sách người tham dự
- ✅ Theo dõi thiết bị cần sử dụng
- ✅ Ghi nhận yêu cầu đặc biệt
- ✅ Trang thái đặt phòng (Tạo Mới, Xác Nhận, Hoàn Thành, Hủy)
- ✅ Lịch họp dạng Calendar

---

## 📊 Database Schema

### quan_ly_tai_san

```
loai_tai_san
├── ma_loai (Char, Unique)
├── ten_loai (Char)
├── mo_ta (Text)
└── tieu_chuan (Text)

tai_san
├── ma_tai_san (Char, Unique)
├── ten_tai_san (Char)
├── loai_tai_san_id (Many2one → loai_tai_san)
├── gia_trinh_ban_dau (Float)
├── gia_tri_hien_tai (Float, Computed)
├── ngay_mua (Date)
├── trang_thai (Selection)
├── nhan_vien_hien_tai_id (Many2one → nhan_vien, Computed)
├── phan_bo_ids (One2many)
└── lich_su_ids (One2many)

phan_bo_tai_san
├── ma_phan_bo (Char, Unique)
├── tai_san_id (Many2one → tai_san)
├── nhan_vien_id (Many2one → nhan_vien)
├── ngay_cap_phat (Date)
├── ngay_ket_thuc (Date)
├── co_bao_hiem (Boolean)
└── trang_thai (Selection)

lich_su_tai_san
├── ma_lich_su (Char, Unique)
├── tai_san_id (Many2one → tai_san)
├── loai_hoat_dong (Selection: bao_tri, sua_chua, nang_cap...)
├── ngay_tao (Date)
├── chi_phi (Float)
└── ket_qua (Selection: thanh_cong, that_bai)
```

### mo_rong_phong_hop

```
phong_hop
├── ma_phong (Char, Unique)
├── ten_phong (Char)
├── loai_phong (Selection)
├── so_cho_ngoi (Integer)
├── co_may_chieu (Boolean)
├── co_wifi (Boolean)
├── trang_thai (Selection)
├── thiet_bi_phong_ids (One2many)
└── dat_phong_ids (One2many)

thiet_bi_phong
├── ma_thiet_bi (Char, Unique)
├── ten_thiet_bi (Char)
├── phong_hop_id (Many2one → phong_hop)
├── tai_san_id (Many2one → tai_san, optional)
├── loai_thiet_bi (Selection)
└── trang_thai (Selection: tot, can_sua, hong)

dat_phong
├── ma_dat_phong (Char, Unique)
├── phong_hop_id (Many2one → phong_hop)
├── nhan_vien_to_chuc_id (Many2one → nhan_vien)
├── ngay_bat_dau (Datetime)
├── ngay_ket_thuc (Datetime)
├── tieu_de_hop (Char)
├── danh_sach_tham_du_ids (Many2many → nhan_vien)
├── thiet_bi_can_su_dung_ids (Many2many → thiet_bi_phong)
├── trang_thai (Selection)
└── calendar_event_id (Many2one → calendar.event)
```

---

## 🔗 Tích Hợp Giữa Các Module

### quan_ly_tai_san ↔ mo_rong_phong_hop

```
Tài Sản (tai_san) 
    ↓
Có thể được sử dụng làm Thiết Bị Phòng (thiet_bi_phong.tai_san_id)
    ↓
Thiết Bị được sử dụng trong Phòng Họp (dat_phong.thiet_bi_can_su_dung_ids)
```

### quan_ly_tai_san ↔ nhan_su

```
Nhân Viên (nhan_vien)
    ↓
Được cấp phát Tài Sản (phan_bo_tai_san.nhan_vien_id)
    ↓
Có thể xem tài sản được cấp phát (nhan_vien.phan_bo_ids)
```

### mo_rong_phong_hop ↔ nhan_su

```
Nhân Viên (nhan_vien)
    ↓
Tổ chức cuộc họp (dat_phong.nhan_vien_to_chuc_id)
    ↓
Tham gia họp (dat_phong.danh_sach_tham_du_ids)
```

---

## 📋 Cài Đặt & Sử Dụng

### 1. Cài Đặt Module

```bash
# Copy hai module vào addons folder
cp -r quan_ly_tai_san /path/to/odoo/addons/
cp -r mo_rong_phong_hop /path/to/odoo/addons/

# Restart Odoo và install modules từ Apps
```

### 2. Dependencies

- **quan_ly_tai_san**: `base`, `nhan_su`, `mail`
- **mo_rong_phong_hop**: `base`, `calendar`, `nhan_su`, `quan_ly_tai_san`, `mail`

---

## 📚 User Interface

### quan_ly_tai_san

**Menu Structure:**
```
Quản Lý Tài Sản
├── Dashboard
├── Tài Sản
│   ├── Danh Sách Tài Sản (Tree + Form)
│   └── Loại Tài Sản (Tree + Form)
├── Phân Bổ & Cấp Phát
│   └── Phân Bổ Tài Sản (Tree + Form)
└── Lịch Sử & Bảo Trì
    └── Lịch Sử Tài Sản (Tree + Form)
```

### mo_rong_phong_hop

**Menu Structure:**
```
Quản Lý Phòng Họp
├── Phòng Họp
│   ├── Danh Sách Phòng (Tree + Form)
│   └── Thiết Bị Phòng (Tree + Form)
└── Đặt & Lịch Họp
    ├── Danh Sách Đặt Phòng (Tree + Form)
    └── Lịch Họp (Calendar + Tree + Form)
```

---

## 🔐 Quyền Hạn (Access Control)

### quan_ly_tai_san

- `access_loai_tai_san_all`: Tất cả nhân viên (Read/Write/Create/Delete)
- `access_tai_san_all`: Tất cả nhân viên (Read/Write/Create/Delete)
- `access_phan_bo_tai_san_all`: Tất cả nhân viên (Read/Write/Create/Delete)
- `access_lich_su_tai_san_all`: Tất cả nhân viên (Read/Write/Create/Delete)

### mo_rong_phong_hop

- `access_phong_hop_all`: Tất cả nhân viên (Read/Write/Create/Delete)
- `access_thiet_bi_phong_all`: Tất cả nhân viên (Read/Write/Create/Delete)
- `access_dat_phong_all`: Tất cả nhân viên (Read/Write/Create/Delete)

---

## 🎨 Sample Data

### quan_ly_tai_san

**Loại Tài Sản:**
- Máy Tính (MT001)
- Nội Thất Văn Phòng (VP001)
- Điện Thoại / Thiết Bị Di Động (DT001)

### mo_rong_phong_hop

**Phòng Họp:**
- Phòng Họp A (PH001) - 20 chỗ
- Phòng Họp B (PH002) - 10 chỗ
- Phòng Đào Tạo (PH003) - 30 chỗ

---

## ⚙️ Validation & Business Rules

### quan_ly_tai_san

- ✅ Mã tài sản phải unique
- ✅ Mã loại tài sản phải unique
- ✅ Ngày mua không được sau ngày tạo record
- ✅ Ngày cấp phát không được sau ngày kết thúc

### mo_rong_phong_hop

- ✅ Mã phòng phải unique
- ✅ Mã đặt phòng phải unique
- ✅ Số chỗ ngồi phải > 0
- ✅ Thời gian bắt đầu < thời gian kết thúc
- ✅ Không thể đặt phòng cho thời gian trong quá khứ
- ✅ Không xung đột đặt phòng (phòng không được đặt 2 lần cùng thời gian)

---

## 🚀 Tính Năng Nâng Cao (Future)

- [ ] Tự động gửi thông báo khi tài sản cần bảo trì
- [ ] AI chatbot giải đáp về tài sản/phòng họp
- [ ] Đồng bộ lịch với Google Calendar
- [ ] Gửi thông báo qua Telegram khi có họp
- [ ] OCR đọc thông tin tài sản từ hóa đơn
- [ ] Dashboard analytics cho tài sản & phòng họp
- [ ] Mobile app quản lý tài sản

---

## 📝 File Structure

```
quan_ly_tai_san/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── loai_tai_san.py
│   ├── tai_san.py
│   ├── phan_bo_tai_san.py
│   └── lich_su_tai_san.py
├── views/
│   ├── menu.xml
│   ├── loai_tai_san_views.xml
│   ├── tai_san_views.xml
│   ├── phan_bo_tai_san_views.xml
│   └── lich_su_tai_san_views.xml
├── security/
│   └── ir.model.access.csv
└── data/
    ├── loai_tai_san_data.xml
    └── demo.xml

mo_rong_phong_hop/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── phong_hop.py
│   ├── thiet_bi_phong.py
│   └── dat_phong.py
├── views/
│   ├── menu.xml
│   ├── phong_hop_views.xml
│   ├── thiet_bi_phong_views.xml
│   └── dat_phong_views.xml
├── security/
│   └── ir.model.access.csv
└── data/
    ├── phong_hop_data.xml
    └── demo.xml
```

---

## 👨‍💻 Tác Giả & Liên Hệ

**FIT-DNU Team**  
GitHub: https://github.com/FIT-DNU/Business-Internship  
License: LGPL-3

---

**✅ Hoàn thành: 30/01/2026**
