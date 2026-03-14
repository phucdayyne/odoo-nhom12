# Hệ thống Quản lý Tài sản & Đặt Phòng Họp (Odoo 15) - Nhóm 12

Dự án này là kết quả của Đồ án (Mức 1 - Giai đoạn 1 & 2), tập trung tối giản hóa và quản lý tập trung thông qua nền tảng Odoo ERP. Dự án bao gồm 2 phân hệ (module) chính:

1. **`quan_ly_tai_san`** (Quản lý Tài Sản)
2. **`mo_rong_phong_hop`** (Mở Rộng Phòng Họp & Đặt lịch)

Hệ thống đã được tối ưu:
- **Ngôn ngữ**: Giao diện và thông báo 100% bằng tiếng Việt.
- **Kiến trúc**: Loại bỏ các model tự chế dư thừa, tích hợp trực tiếp vào nhân của Odoo (`hr.employee` và `calendar.event`).
- **Dữ liệu**: Nạp sẵn Demo Data phong phú cho mọi chức năng nhằm mục đích báo cáo dễ dàng nhất.

---

## 🚀 Hướng Dẫn Cài Đặt và Chạy Hệ Thống

Dự án này được thiết lập để chạy Odoo trực tiếp trên máy của bạn thông qua Script Python cung cấp sẵn (odoo-bin.py), không cần cài đặt qua Docker phức tạp.

### Yêu Cầu Cấu Hình
- Môi trường: Máy tính đã cài đặt Python 3.7+ và PostgreSQL (đã tạo sẵn thông tin User và Pass phù hợp với file cấu hình).
- Đảm bảo môi trường ảo (Virtual Environment) đã cài đặt đủ thư viện qua `requirements.txt`.

### Bước 1: Khởi động Odoo Server bằng Terminal
Mở ứng dụng Command Prompt (CMD) hoặc PowerShell, di chuyển tới thư mục chứa Project trên máy của bạn (`e:\hoinhapdoanhnghiep\nhom12`) và chạy lệnh sau để khởi động Odoo:

```bash
python odoo-bin.py -p 8070
```
*Lưu ý: Lệnh này sẽ tham chiếu khởi chạy Odoo Server ở cổng 8070. Bạn có thể truyền file cấu hình `odoo-clean.conf` hoặc `odoo-fresh.conf` thông qua tham số `-c`.*

### Bước 2: Đăng nhập Odoo và Tạo Database Mới
1. Khi terminal báo Odoo Server đang chạy, mở trình duyệt web và truy cập vào: [http://localhost:8070](http://localhost:8070)
2. Hệ thống sẽ hiển thị màn hình tạo Database (Database Creation).
    - **Database Name**: Tùy chọn (Ví dụ: `odoo_do_an_k17`)
    - **Email / Password**: Tạo tài khoản Quản trị viên (Ví dụ: `admin` / `admin`)
    - **Phone**: Bỏ trống.
    - **Language**: **Tiếng Việt (Vietnamese)** (Quan trọng: Chọn Tiếng Việt để đồng bộ toàn bộ ngôn ngữ hệ thống).
    - **Country**: Vietnam
    - **Demo data**: LƯU Ý, mặc dù chúng ta có Demo data riêng, bạn CÓ THỂ tích hoặc không tích tùy nhu cầu, nhưng dữ liệu mẫu của module sẽ luôn tự động được nạp khi cài đặt.
3. Nhấn **Create database**. Odoo sẽ mất 1 phút để tạo.

### Bước 4: Cài Đặt (Install) Các Modules
1. Khi đã vào trong màn hình chính Odoo, vào mục **Settings (Thiết lập)** -> Kích hoạt **Developer Mode (Chế độ phát triển)** (thường ở cuối trang thiết lập).
2. Vào ứng dụng **Apps (Ứng dụng)**.
3. Nhấn chọn **Update Apps List (Cập nhật danh sách ứng dụng)** trên thanh Menu và xác nhận.
4. Xóa bộ lọc `Apps` mặc định ở thanh tìm kiếm thay vào đó gõ tìm: `quan_ly_tai_san` và `mo_rong_phong_hop`.
5. Nhấn nút **Install (Cài đặt)**, ưu tiên cài đặt module **Quản lý Tài Sản** trước, sau đó là **Mở Rộng Phòng Họp** (hệ thống sẽ tự nhận diện dependency và cài tự động).
6. Quá trình hoàn tất, các icon "Quản lý Tài sản" và "Lịch trình" (Calendar) sẽ hiện trên trang chủ cùng giao diện 100% tiếng Việt của chúng ta.

---

## 🌟 Chức Năng Nổi Bật Kể Trong Báo Cáo

Dữ liệu để trình chiếu đã được tích hợp sẵn (Demo Data), khi cài module thành công bạn sẽ lập tức thấy những chức năng sau hoạt động:

### 1. Quản Lý Tài Sản & Thiết Bị (Phân hệ Tài Sản)
- Danh mục toàn bộ tài sản được khai báo (Ví dụ: Máy chiếu Laser, Hệ thống loa, hay chính là các Căn phòng họp VIP).
- Trường **"Là Phòng Họp" (is_phong_hop)** được tích phân loại sẵn, đi kèm thống kê **Sức Chứa**.

### 2. Đặt Lịch Phòng Họp (Phân hệ Calendar / Mở Rộng Phòng Họp)
- **Tích hợp Core Odoo**: Việc đặt phòng được gắn thẳng vào ứng dụng Calendar của Odoo, giúp lập lịch họp trực quan trên lưới Calendar.
- **Validation Thông Minh**: Nếu bạn tạo cuộc họp trùng giờ Phòng đã bận, hoặc vượt quá Sức Chứa khai báo ở module Tài Sản, hệ thống sẽ chèn ràng buộc và báo lỗi tiếng Việt nổi bật trên màn hình.
- **Dịch Vụ Đi Kèm**: Chức năng gọi Teabreak, Hỗ trợ IT nội bộ ngay trong lúc book lịch. Tính năng này được mở rộng theo yêu cầu GĐ 2.

### 3. Tích hợp Công Nghệ Cao (AI & Telegram)
- Hệ thống hỗ trợ Tóm Tắt Cuộc Họp bằng AI ngay trên module, nhận dữ liệu lịch họp và tự sinh văn bản tóm tắt nhanh chóng.
- Hệ thống Gắn thông báo về Telegram để gửi thông tin cho Nhân viên (đã thiết lập liên kết model Nhắn Tin với Employee Core chuẩn của Odoo).

---

## 🛠 Nếu gặp lỗi hoặc hệ thống bị Crash?
Đây là một dự án can thiệp thẳng vào hệ CSDL Odoo. Nếu bạn vô tình test hỏng Database cũ:
1. Đừng mất công gỡ cài đặt. Hãy ra màn hình quản lý DB (`http://localhost:8070/web/database/manager`).
2. Xóa DB cũ đi.
3. Tạo 1 DB mới tinh và cài đặt lại Module theo Bước 4. Lỗi sẽ 100% được khắc phục do chúng ta đã có code Python chuẩn.

Chúc nhóm thành công với Đồ án môn học!
