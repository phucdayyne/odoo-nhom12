---
![Ubuntu](https://img.shields.io/badge/Ubuntu-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![GitLab](https://img.shields.io/badge/gitlab-%23181717.svg?style=for-the-badge&logo=gitlab&logoColor=white)
![Postgres](https://img.shields.io/badge/postgres-%23316192.svg?style=for-the-badge&logo=postgresql&logoColor=white)

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
[![security: bandit](https://img.shields.io/badge/security-bandit-yellow.svg)](https://github.com/PyCQA/bandit)


# 1. Giới Thiệu Hệ Thông
Trong quá trình vận hành, doanh nghiệp thường gặp khó khăn trong việc quản lý tài sản và phòng họp do dữ liệu phân tán, đặt lịch thủ công và thiếu công cụ theo dõi tập trung. Điều này dẫn đến trùng lịch, thất thoát tài sản và giảm hiệu quả sử dụng nguồn lực.
Dự án Module Quản lý Tài sản & Quản lý Phòng họp được xây dựng nhằm số hóa và tự động hóa các quy trình quản lý, giúp doanh nghiệp sử dụng tài nguyên hiệu quả và minh bạch hơn.

**Các tính năng chính:**

*Quản lý tài sản: danh sách tài sản, gán tài sản, theo dõi tình trạng và bảo trì
*Quản lý phòng họp: quản lý phòng, đặt phòng, kiểm soát trùng lịch, gắn tài sản cho phòng
*Báo cáo & thống kê: hỗ trợ theo dõi và ra quyết định

**Ứng dụng công nghệ mới**
AI/LLM: trợ lý ảo hướng dẫn quy trình, tóm tắt nội dung họp, OCR hóa đơn/chứng từ
External API: đồng bộ Google Calendar, gửi thông báo qua Zalo/Telegram/Email


# 2. Các Module Chính

## 2.1. Module Quản lý Nhân sự 
Quản lý tập trung thông tin nhân sự, hỗ trợ phân quyền và liên kết dữ liệu với các module khác (tài sản, phòng họp).

**Các tính năng chính:**
*   **Quản lý cơ cấu tổ chức:**
    *   **Quản lý Phòng ban 
    *   **Quản lý Chức vụ 
*   **Hồ sơ nhân viên 
*   **Quản lý hồ sơ năng lực:**
    *   **Chứng chỉ & Bằng cấp 
    *   **Lịch sử công tác 
*   **Quản lý chấm công & tiền lương:**
    *   **Chấm công 
    *   **Vi phạm chấm công
    *   **Tăng ca 
    *   **Bảng lương 
*   **Tracking
## 2.2. Module Quản lý Tài sản 
Module tập trung vào việc giám sát, định giá và tối ưu hóa hiệu suất sử dụng tài sản của doanh nghiệp.

**Các tính năng chính:**
*   **Quản lý danh mục
*   **Quản lý tài sản 
*   **Vận hành & Khai thác:**
    *   **Phân bổ 
    *   **Mượn & Trả
    *   **Luân chuyển
*   **Tài chính & Kế toán:**
    *   **Khấu hao 
    *   **Kiểm kê
    *   **Thanh lý 
*   **Bảo trì & Mua sắm:**
    *   **Bảo trì
    *   **Mua sắm 
*   **Báo cáo 
**Hình ảnh minh họa:**
![Dashboard](./images/overview.png)
*(Giao diện tổng quan)*

## 2.3.Module Quản lý Phòng họp
Giải pháp tối ưu hóa việc sử dụng không gian chung, tích hợp chặt chẽ với quản lý tài sản.

**Các tính năng chính:**
*   **Quản lý danh sách phòng họp:** Thông tin chi tiết về sức chứa, trang thiết bị đi kèm.
*   **Đặt phòng :**
    *   Quy trình phê duyệt chặt chẽ: **Nháp -> Chờ duyệt -> Đã duyệt / Từ chối**.
    *   Tự động phát hiện xung đột lịch họp.
*   **Dịch vụ đi kèm:** Đặt kèm các dịch vụ (Teabreak, thiết bị hỗ trợ) ngay trên đơn đặt phòng.
*   **Tích hợp Tài sản:**
    *   Coi phòng họp là một loại "Tài sản dùng chung".
    *   Đồng bộ trạng thái maintenance (bảo trì) của phòng với khả năng đặt phòng.
*   **Bảng tin :** Thông báo nội bộ liên quan đến sử dụng phòng họp.

---

# 3. Hướng dẫn Cài đặt & Triển khai

## 3.1. Yêu cầu hệ thống 
*   **Hệ điều hành:** Ubuntu 20.04/22.04 (Khuyến nghị) hoặc các bản phân phối Linux tương đương.
*   **Python:** v3.8 trở lên.
*   **Database:** PostgreSQL 12+.

## 3.2. Cài đặt chi tiết

### Bước 1: Clone dự án
Tải mã nguồn về máy local:
```bash
git clone https://github.com/anhuyn/TTDN-16-02-N6.git
cd TTDN-15-04-N6
# Checkout branch nếu cần
# git checkout <branch_name>
```

### Bước 2: Cài đặt thư viện hệ thống
Cài đặt các gói phụ thuộc cần thiết cho Odoo và thư viện Python:
```bash
sudo apt-get update
sudo apt-get install -y libxml2-dev libxslt-dev libldap2-dev libsasl2-dev libssl-dev \
    python3.10-distutils python3.10-dev build-essential libffi-dev zlib1g-dev \
    python3.10-venv libpq-dev docker-compose
```

### Bước 3: Thiết lập môi trường ảo (Virtual Environment)
Khuyến nghị sử dụng `venv` để cô lập môi trường chạy:
```bash
# Tạo môi trường ảo
python3.10 -m venv ./venv

# Kích hoạt môi trường
source venv/bin/activate

# Cài đặt các thư viện Python
pip3 install -r requirements.txt
```

### Bước 4: Khởi tạo Database (PostgreSQL)
Sử dụng Docker để khởi tạo container PostgreSQL nhanh chóng:
```bash
# Khởi chạy container database ở chế độ background
sudo docker-compose up -d
```
*Lưu ý: Kiểm tra file `docker-compose.yml` để đảm bảo cổng 5434 chưa được sử dụng.*

### Bước 5: Cấu hình Odoo
Tạo file cấu hình `odoo.conf` tại thư mục gốc của dự án:

```ini
[options]
addons_path = addons
db_host = localhost
db_password = odoo
db_user = odoo
db_port = 5434
xmlrpc_port = 8069
```

### Bước 6: Khởi chạy hệ thống
Kích hoạt hệ thống và cập nhật danh sách module:

```bash
python3 odoo-bin.py -c odoo.conf -u all
```

**Truy cập hệ thống:**
*   Mở trình duyệt và truy cập: `http://localhost:8069/`
*   Đăng nhập với tài khoản quản trị viên mặc định (nếu có) hoặc tạo cơ sở dữ liệu mới.

---
© 2024 Nhóm TTDN-16-02-N6. All rights reserved.
