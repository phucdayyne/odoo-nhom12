# 📋 Cập Nhật Email Template - Hướng Dẫn Hoàn Thành

## ✅ Công Việc Đã Hoàn Thành

### 1. Tạo Email Template Mới (Đơn Giản, Clean)
**File:** `mo_rong_phong_hop/data/email_template_dat_phong.xml`

- ✅ Loại bỏ tất cả `format_datetime()` (không hỗ trợ)
- ✅ Loại bỏ `len()` function
- ✅ Loại bỏ `datetime.now()`
- ✅ Sử dụng Python `.strftime()` thay vào
- ✅ Đơn giản hóa `email_to` field
- ✅ Sử dụng `<![CDATA[...]]>` để HTML render đúng
- ✅ Template sạch, không có raw Odoo syntax visible

### 2. Cập Nhật Manifest
**File:** `mo_rong_phong_hop/__manifest__.py`

- ✅ Thay đổi reference từ `email_template.xml` thành `email_template_dat_phong.xml`

### 3. Sao Chép Files
- ✅ Copy `email_template_dat_phong.xml` → `C:\odoo15\addons\mo_rong_phong_hop\data\`
- ✅ Copy `__manifest__.py` → `C:\odoo15\addons\mo_rong_phong_hop\`
- ✅ Xóa file cũ `email_template.xml` để tránh conflict

---

## 🚀 Bước Tiếp Theo (BẮT BUỘC)

### Cách 1: Qua Odoo Web Interface (Được Recommend)

1. **Khởi động Odoo Server** (nếu chưa chạy)
   - Tìm cách start Odoo service (dùng command/batch file trước đó)
   - Hoặc chạy: `python odoo-bin.py` tại `C:\odoo15`

2. **Truy cập Odoo**
   - Mở browser → `http://Admin-PC:8069` hoặc `http://localhost:8069`

3. **Update Module**
   - Đăng nhập → Apps → Tìm `mo_rong_phong_hop`
   - Click vào module → Click nút **"Upgrade"**
   - Chờ module load xong (sẽ thấy "Module updated successfully")

4. **Test Email**
   - Vào Quản Lý Phòng Họp → Chọn 1 đặt phòng
   - Click nút **"Xác Nhận"**
   - Email sẽ được gửi với template mới (sạch, định dạng đẹp)

---

### Cách 2: Qua Terminal (Nếu Có Credentials)

```bash
cd E:\hội nhập doanh nghiệp\TTDN-16-02-N6-main
python odoo-bin.py -d odoo_test -u mo_rong_phong_hop --stop-after-init
```

**Lưu ý:** Cần PostgreSQL credentials đúng (hiện tại có vấn đề auth)

---

## 🔍 Xác Nhận Email Template

Template mới có:
- ✅ Clean HTML formatting
- ✅ Table với meeting details
- ✅ Date/time rendering dùng `.strftime()`
- ✅ Conditional blocks (nếu có mô tả)
- ✅ Không có raw `${...}` syntax hiển thị
- ✅ Subject đơn giản: "Xác nhận: {meeting_title}"

---

## 📝 Ghi Chú

- Files đã được cập nhật tại:
  - Source: `E:\hội nhập doanh nghiệp\TTDN-16-02-N6-main\addons\mo_rong_phong_hop\`
  - Deployed: `C:\odoo15\addons\mo_rong_phong_hop\`

- Email sẽ được gửi khi click "Xác Nhận" trên form đặt phòng
- Calendar event sẽ tự động được tạo
- Không cần sửa code Python, chỉ cần reload module

---

**Status:** ✅ **SẴN SỰ - CHỈ CẦN RELOAD MODULE**

