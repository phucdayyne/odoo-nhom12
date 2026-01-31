# HƯỚNG DẪN TRIỂN KHAI ĐỀ TÀI - SỬ DỤNG CODE HIỆN TẠI LÀM KHUNG

## 📋 MỤC TIÊU ĐỀ TÀI
Dựa trên tài liệu yêu cầu, đề tài cần triển khai hệ thống ERP với 3 mức độ tích hợp:

### **MỨC 1: TÍCH HỢP HỆ THỐNG (System Integration)**
- Module HRM kết hợp tích hợp với Database
- Dữ liệu nhân sự là nền tảng cho các module khác (Tài sản, Phòng họp...)

### **MỨC 2: TỰ ĐỘNG HÓA QUY TRÌNH (Process Automation)**
- Sử dụng tính năng Event-driven
- Ví dụ: Khi "Đơn hàng" được xác nhận → Tự động tạo "Phiếu xuất kho" và cập nhật "Số cái kế toán"

### **MỨC 3: ỨNG DỤNG CÔNG NGHỆ MỚI (AI & External API)**
- Tích hợp AI/LLM (OpenAI, Gemini)
- External API: Google Calendar, Telegram/Zalo...
- OCR: Đọc văn bản từ hóa đơn/CV

---

## 🏗️ CẤU TRÚC CODE HIỆN TẠI

### **1. Modules Đã Có:**
```
addons/
├── quan_ly_tai_san/          # Quản lý tài sản
│   ├── models/
│   │   ├── tai_san.py        # Model tài sản
│   │   ├── loai_tai_san.py   # Phân loại tài sản
│   │   └── phan_bo_tai_san.py
│   └── __manifest__.py
│
├── mo_rong_phong_hop/        # Quản lý phòng họp
│   ├── models/
│   │   ├── dat_phong.py      # Đặt phòng
│   │   ├── phong_hop.py
│   │   └── thiet_bi_phong.py
│   └── __manifest__.py
│
├── nhan_su/                  # Module HRM cơ bản
└── quan_ly_van_ban/          # Quản lý văn bản (nếu có)
```

### **2. Pattern Odoo Module Chuẩn:**
```python
# models/model_name.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class TenModel(models.Model):
    _name = 'ten_model'
    _description = 'Mô Tả Model'
    _rec_name = 'ten_hien_thi'
    _order = 'ngay_tao desc'
    
    # Fields
    ten_field = fields.Char('Label', required=True)
    
    # Constraints
    @api.constrains('field_name')
    def _check_constraint(self):
        # Logic validation
        pass
    
    # Compute methods
    @api.depends('field1')
    def _compute_field2(self):
        # Logic tính toán
        pass
    
    # Actions
    def action_method(self):
        # Logic xử lý
        pass
```

---

## 🎯 TRIỂN KHAI THEO YÊU CẦU ĐỀ TÀI

## **MỨC 1: TÍCH HỢP HỆ THỐNG - CÁCH LÀM VỚI CODE HIỆN TẠI**

### ✅ **Đã Hoàn Thành:**
Code hiện tại đã tích hợp tốt giữa các module:

```python
# mo_rong_phong_hop/models/dat_phong.py (dòng 34-35)
nhan_vien_to_chuc_id = fields.Many2one('nhan_vien', 'Nhân Viên Tổ Chức', required=True)
danh_sach_tham_du_ids = fields.Many2many('nhan_vien', ...)

# quan_ly_tai_san/models/tai_san.py (dòng 54)
nhan_vien_hien_tai_id = fields.Many2one('nhan_vien', 'Nhân Viên Hiện Tại', ...)
```

**Giải thích:**
- Module `mo_rong_phong_hop` depend on `nhan_su` → Dữ liệu nhân viên từ HRM
- Module `quan_ly_tai_san` depend on `nhan_su` → Phân bổ tài sản cho nhân viên
- ✅ **Đáp ứng MỨC 1**: Database shared, các module liên kết qua Foreign Key

### 🔧 **Cách Mở Rộng:**
Nếu cần tích hợp thêm module mới (ví dụ: Quản lý dự án):

```python
# addons/quan_ly_du_an/__manifest__.py
{
    'name': 'Quản Lý Dự Án',
    'depends': ['base', 'nhan_su', 'quan_ly_tai_san'],
    # ...
}

# addons/quan_ly_du_an/models/du_an.py
from odoo import models, fields, api

class DuAn(models.Model):
    _name = 'du_an'
    _description = 'Dự Án'
    
    ten_du_an = fields.Char('Tên Dự Án', required=True)
    nguoi_phu_trach_id = fields.Many2one('nhan_vien', 'Người Phụ Trách')  # Link tới HRM
    thanh_vien_ids = fields.Many2many('nhan_vien', 'du_an_nhan_vien_rel')
    tai_san_su_dung_ids = fields.Many2many('tai_san', 'du_an_tai_san_rel')  # Link tới Tài sản
```

---

## **MỨC 2: TỰ ĐỘNG HÓA QUY TRÌNH (Process Automation)**

### 📌 **Cách Sử Dụng `base_automation` của Odoo:**

Odoo 15 có sẵn module `base_automation` - không cần code Python!

#### **Ví dụ 1: Tự động gửi email khi đặt phòng được xác nhận**

1. **Vào Settings → Technical → Automation → Automated Actions**
2. **Tạo action mới:**
   ```
   Model: Đặt Phòng Họp (dat_phong)
   Trigger: On Update
   Before Update Domain: [['trang_thai', '!=', 'xac_nhan']]
   Filter Domain: [['trang_thai', '=', 'xac_nhan']]
   
   Action To Do: Send Email
   Email Template: Tạo template với nội dung:
       "Cuộc họp ${object.tieu_de_hop} đã được xác nhận!"
   ```

#### **Ví dụ 2: Tự động cập nhật trạng thái tài sản khi phân bổ**

**Bước 1: Thêm method vào model `PhanBoTaiSan`:**

```python
# addons/quan_ly_tai_san/models/phan_bo_tai_san.py

class PhanBoTaiSan(models.Model):
    _name = 'phan_bo_tai_san'
    
    # ... existing code ...
    
    def write(self, vals):
        """Override write để tự động cập nhật trạng thái tài sản"""
        res = super(PhanBoTaiSan, self).write(vals)
        
        # Tự động set tài sản thành "Đang Sử Dụng" khi phân bổ
        for record in self:
            if record.tai_san_id and not record.ngay_ket_thuc:
                record.tai_san_id.write({'trang_thai': 'dang_su_dung'})
        
        return res
    
    @api.model
    def create(self, vals):
        """Override create để tự động cập nhật trạng thái tài sản"""
        res = super(PhanBoTaiSan, self).create(vals)
        
        # Tự động set tài sản thành "Đang Sử Dụng"
        if res.tai_san_id:
            res.tai_san_id.write({'trang_thai': 'dang_su_dung'})
        
        return res
```

#### **Ví dụ 3: Tự động tạo Calendar Event khi đặt phòng**

**Code đã có sẵn cơ bản trong `dat_phong.py`, cần hoàn thiện:**

```python
# addons/mo_rong_phong_hop/models/dat_phong.py

class DatPhong(models.Model):
    _name = 'dat_phong'
    
    # ... existing code ...
    
    def _tao_calendar_event(self):
        """Tự động tạo calendar event"""
        for record in self:
            if not record.calendar_event_id:
                # Tạo event mới
                event_vals = {
                    'name': record.tieu_de_hop,
                    'start': record.ngay_bat_dau,
                    'stop': record.ngay_ket_thuc,
                    'description': record.mo_ta or '',
                    'location': record.phong_hop_id.ten_phong,
                    'user_id': record.nhan_vien_to_chuc_id.user_id.id if record.nhan_vien_to_chuc_id.user_id else False,
                    # Thêm người tham dự
                    'partner_ids': [(6, 0, record.danh_sach_tham_du_ids.mapped('partner_id').ids)],
                }
                event = self.env['calendar.event'].create(event_vals)
                record.calendar_event_id = event.id
    
    def action_xac_nhan(self):
        """Xác nhận đặt phòng - Tự động tạo calendar event"""
        self.trang_thai = 'xac_nhan'
        self._tao_calendar_event()  # ← TỰ ĐỘNG HÓA
        
        # Gửi email thông báo (sử dụng mail template)
        template = self.env.ref('mo_rong_phong_hop.email_template_dat_phong_xac_nhan', raise_if_not_found=False)
        if template:
            template.send_mail(self.id, force_send=True)
    
    def action_huy(self):
        """Hủy đặt phòng - Tự động xóa calendar event"""
        self.trang_thai = 'huy'
        
        # Xóa calendar event
        if self.calendar_event_id:
            self.calendar_event_id.unlink()
```

**Tạo Email Template:**

```xml
<!-- addons/mo_rong_phong_hop/data/email_template.xml -->
<odoo>
    <record id="email_template_dat_phong_xac_nhan" model="mail.template">
        <field name="name">Đặt Phòng: Xác Nhận</field>
        <field name="model_id" ref="model_dat_phong"/>
        <field name="subject">Cuộc họp "${object.tieu_de_hop}" đã được xác nhận</field>
        <field name="body_html"><![CDATA[
            <p>Xin chào,</p>
            <p>Cuộc họp <strong>${object.tieu_de_hop}</strong> đã được xác nhận:</p>
            <ul>
                <li>Phòng họp: ${object.phong_hop_id.ten_phong}</li>
                <li>Thời gian: ${object.ngay_bat_dau} - ${object.ngay_ket_thuc}</li>
                <li>Người tổ chức: ${object.nhan_vien_to_chuc_id.ho_ten_dem} ${object.nhan_vien_to_chuc_id.ten}</li>
            </ul>
        ]]></field>
    </record>
</odoo>
```

**Thêm vào `__manifest__.py`:**
```python
'data': [
    # ...
    'data/email_template.xml',  # ← Thêm dòng này
],
```

---

## **MỨC 3: ỨNG DỤNG CÔNG NGHỆ MỚI (AI & External API)**

### 🤖 **A. TÍCH HỢP AI/LLM (OpenAI/Gemini)**

#### **Ví dụ: Tự động tóm tắt nội dung cuộc họp**

**Bước 1: Cài đặt thư viện**
```bash
pip install openai
```

**Bước 2: Thêm vào `requirements.txt`:**
```
openai>=1.0.0
```

**Bước 3: Thêm method vào model:**

```python
# addons/mo_rong_phong_hop/models/dat_phong.py

import openai
import logging

_logger = logging.getLogger(__name__)

class DatPhong(models.Model):
    _name = 'dat_phong'
    
    # ... existing code ...
    
    # Thêm field mới
    tom_tat_ai = fields.Text('Tóm Tắt AI', readonly=True)
    
    def action_tom_tat_ai(self):
        """Sử dụng AI để tóm tắt nội dung cuộc họp"""
        for record in self:
            try:
                # Lấy API key từ System Parameter
                api_key = self.env['ir.config_parameter'].sudo().get_param('openai_api_key')
                if not api_key:
                    raise ValidationError('Vui lòng cấu hình OpenAI API Key trong System Parameters!')
                
                # Chuẩn bị prompt
                prompt = f"""
                Tóm tắt cuộc họp sau đây:
                
                Tiêu đề: {record.tieu_de_hop}
                Loại họp: {dict(record._fields['loai_hop'].selection).get(record.loai_hop)}
                Mô tả: {record.mo_ta or 'Không có'}
                Số người tham dự: {record.so_luong_du_kien}
                Yêu cầu đặc biệt: {record.yeu_cau_dac_biet or 'Không có'}
                
                Hãy tóm tắt ngắn gọn (3-5 câu):
                """
                
                # Gọi OpenAI API
                openai.api_key = api_key
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "Bạn là trợ lý tóm tắt cuộc họp chuyên nghiệp."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=200,
                    temperature=0.7,
                )
                
                # Lưu kết quả
                tom_tat = response.choices[0].message.content.strip()
                record.tom_tat_ai = tom_tat
                
                _logger.info(f"AI Summary for {record.ma_dat_phong}: {tom_tat}")
                
            except Exception as e:
                _logger.error(f"Error calling OpenAI: {str(e)}")
                raise ValidationError(f'Lỗi khi gọi AI: {str(e)}')
```

**Bước 4: Thêm button vào view:**

```xml
<!-- addons/mo_rong_phong_hop/views/dat_phong_views.xml -->
<record id="view_dat_phong_form" model="ir.ui.view">
    <field name="name">dat_phong.form</field>
    <field name="model">dat_phong</field>
    <field name="arch" type="xml">
        <form>
            <header>
                <button name="action_tom_tat_ai" 
                        string="🤖 Tóm Tắt AI" 
                        type="object" 
                        class="btn-primary"/>
            </header>
            <sheet>
                <!-- ... existing fields ... -->
                <group>
                    <field name="tom_tat_ai" widget="html"/>
                </group>
            </sheet>
        </form>
    </field>
</record>
```

**Bước 5: Cấu hình API Key:**
Vào **Settings → Technical → Parameters → System Parameters** và tạo:
- Key: `openai_api_key`
- Value: `sk-...` (API key của bạn)

---

### 📅 **B. TÍCH HỢP EXTERNAL API - GOOGLE CALENDAR**

**Odoo 15 đã có module `google_calendar` sẵn!**

**Bước 1: Install module `google_calendar`**

**Bước 2: Kết nối Calendar Event của module với Google:**

```python
# addons/mo_rong_phong_hop/models/dat_phong.py

class DatPhong(models.Model):
    _name = 'dat_phong'
    
    # ... existing code ...
    
    def _tao_calendar_event(self):
        """Tự động tạo calendar event (sẽ sync với Google nếu đã cấu hình)"""
        for record in self:
            if not record.calendar_event_id:
                event_vals = {
                    'name': record.tieu_de_hop,
                    'start': record.ngay_bat_dau,
                    'stop': record.ngay_ket_thuc,
                    'description': record.mo_ta or '',
                    'location': record.phong_hop_id.ten_phong,
                    'user_id': record.nhan_vien_to_chuc_id.user_id.id,
                    'partner_ids': [(6, 0, record.danh_sach_tham_du_ids.mapped('partner_id').ids)],
                    
                    # Google Calendar specific
                    'videocall_location': 'google_meet',  # Tự động tạo Google Meet link!
                }
                event = self.env['calendar.event'].create(event_vals)
                record.calendar_event_id = event.id
                
                # Sync với Google Calendar (nếu user đã kết nối)
                if event.user_id.google_calendar_token:
                    event._sync_google_calendar()
```

**User cần:**
1. Vào Settings → General Settings → Integrations → Google Calendar
2. Cấu hình Client ID/Secret
3. Mỗi user vào My Profile → Google Calendar → Sync

---

### 📧 **C. TÍCH HỢP TELEGRAM/ZALO**

#### **Telegram Bot - Gửi thông báo khi đặt phòng**

**Bước 1: Tạo Telegram Bot**
- Nhắn `/newbot` cho @BotFather
- Lấy Bot Token

**Bước 2: Cài đặt thư viện:**
```bash
pip install python-telegram-bot
```

**Bước 3: Code:**

```python
# addons/mo_rong_phong_hop/models/dat_phong.py

import telegram
import logging

_logger = logging.getLogger(__name__)

class DatPhong(models.Model):
    _name = 'dat_phong'
    
    # ... existing code ...
    
    def _gui_thong_bao_telegram(self):
        """Gửi thông báo qua Telegram"""
        for record in self:
            try:
                # Lấy Bot Token từ System Parameter
                bot_token = self.env['ir.config_parameter'].sudo().get_param('telegram_bot_token')
                chat_id = self.env['ir.config_parameter'].sudo().get_param('telegram_chat_id')
                
                if not bot_token or not chat_id:
                    _logger.warning("Telegram chưa được cấu hình!")
                    return
                
                # Tạo message
                message = f"""
🔔 **Đặt phòng mới**

📅 **{record.tieu_de_hop}**
🏢 Phòng: {record.phong_hop_id.ten_phong}
⏰ Thời gian: {record.ngay_bat_dau.strftime('%d/%m/%Y %H:%M')}
👤 Người tổ chức: {record.nhan_vien_to_chuc_id.ho_ten_dem} {record.nhan_vien_to_chuc_id.ten}
👥 Số người: {record.so_luong_du_kien}
                """
                
                # Gửi message
                bot = telegram.Bot(token=bot_token)
                bot.send_message(
                    chat_id=chat_id, 
                    text=message,
                    parse_mode=telegram.ParseMode.MARKDOWN
                )
                
                _logger.info(f"Đã gửi thông báo Telegram cho {record.ma_dat_phong}")
                
            except Exception as e:
                _logger.error(f"Lỗi gửi Telegram: {str(e)}")
    
    def action_xac_nhan(self):
        """Xác nhận đặt phòng - Gửi thông báo Telegram"""
        res = super(DatPhong, self).action_xac_nhan()
        self._gui_thong_bao_telegram()  # ← TỰ ĐỘNG GỬI
        return res
```

**Cấu hình System Parameters:**
- `telegram_bot_token`: Token từ BotFather
- `telegram_chat_id`: ID của group/channel (lấy bằng cách add bot vào group rồi gọi getUpdates)

---

### 🔍 **D. OCR - ĐỌC VĂN BẢN TỪ ẢNH**

#### **Ví dụ: Tự động đọc thông tin từ hóa đơn mua tài sản**

**Bước 1: Cài đặt thư viện:**
```bash
pip install pytesseract Pillow
# Cài Tesseract OCR: https://github.com/tesseract-ocr/tesseract
```

**Bước 2: Code:**

```python
# addons/quan_ly_tai_san/models/tai_san.py

import pytesseract
from PIL import Image
import io
import base64
import re
import logging

_logger = logging.getLogger(__name__)

class TaiSan(models.Model):
    _name = 'tai_san'
    
    # ... existing code ...
    
    # Thêm field mới
    anh_hoa_don = fields.Binary('Ảnh Hóa Đơn')
    ocr_result = fields.Text('Kết Quả OCR', readonly=True)
    
    def action_doc_hoa_don_ocr(self):
        """Sử dụng OCR để đọc thông tin từ hóa đơn"""
        for record in self:
            if not record.anh_hoa_don:
                raise ValidationError('Vui lòng upload ảnh hóa đơn!')
            
            try:
                # Decode base64 image
                image_data = base64.b64decode(record.anh_hoa_don)
                image = Image.open(io.BytesIO(image_data))
                
                # OCR
                text = pytesseract.image_to_string(image, lang='vie')  # Vietnamese
                record.ocr_result = text
                
                # Tự động extract thông tin
                # Tìm giá trị (ví dụ: "Tổng: 1,500,000 VND")
                gia_match = re.search(r'(\d{1,3}(?:,\d{3})*)\s*VND', text)
                if gia_match:
                    gia_str = gia_match.group(1).replace(',', '')
                    record.gia_trinh_ban_dau = float(gia_str)
                
                # Tìm ngày (ví dụ: "15/03/2024")
                ngay_match = re.search(r'(\d{2}/\d{2}/\d{4})', text)
                if ngay_match:
                    from datetime import datetime
                    ngay_str = ngay_match.group(1)
                    record.ngay_mua = datetime.strptime(ngay_str, '%d/%m/%Y').date()
                
                _logger.info(f"OCR completed for {record.ma_tai_san}")
                
            except Exception as e:
                _logger.error(f"OCR Error: {str(e)}")
                raise ValidationError(f'Lỗi OCR: {str(e)}')
```

**Thêm button vào view:**

```xml
<!-- addons/quan_ly_tai_san/views/tai_san_views.xml -->
<button name="action_doc_hoa_don_ocr" 
        string="🔍 Đọc Hóa Đơn (OCR)" 
        type="object" 
        class="btn-warning"
        attrs="{'invisible': [('anh_hoa_don', '=', False)]}"/>

<group>
    <field name="anh_hoa_don" widget="image"/>
    <field name="ocr_result"/>
</group>
```

---

## 📊 **TỔNG KẾT: CÁCH SỬ DỤNG CODE HIỆN TẠI**

| Yêu Cầu Đề Tài | Module Hiện Tại | Cách Triển Khai |
|----------------|-----------------|-----------------|
| **MỨC 1: System Integration** | ✅ `quan_ly_tai_san`, `mo_rong_phong_hop` | Đã có Many2one/Many2many links giữa modules |
| **MỨC 2: Process Automation** | ⚠️ Cơ bản | Thêm `base_automation` + override `create/write` methods |
| **MỨC 3: AI/External API** | ❌ Chưa có | Thêm methods gọi OpenAI, Google Calendar, Telegram, OCR |

---

## 🚀 **KẾ HOẠCH TRIỂN KHAI**

### **Tuần 1-2: Hoàn thiện MỨC 1 & 2**
- [ ] Review lại tất cả relationships giữa modules
- [ ] Implement Process Automation (email, calendar event tự động)
- [ ] Tạo Automated Actions trong Odoo UI

### **Tuần 3-4: Triển khai MỨC 3**
- [ ] Tích hợp OpenAI cho tóm tắt cuộc họp
- [ ] Kết nối Google Calendar (sử dụng module có sẵn)
- [ ] Implement Telegram Bot
- [ ] OCR cho hóa đơn tài sản

### **Tuần 5-6: Testing & Documentation**
- [ ] Viết test cases
- [ ] Tạo video demo
- [ ] Viết báo cáo kỹ thuật

---

## 📝 **GHI CHÚ QUAN TRỌNG**

### **1. System Parameters để cấu hình:**
Vào **Settings → Technical → Parameters → System Parameters** và tạo:
```
openai_api_key = sk-...
telegram_bot_token = 123456:ABC-DEF...
telegram_chat_id = -1001234567890
google_calendar_client_id = ...
google_calendar_client_secret = ...
```

### **2. Dependencies cần cài:**
```bash
# requirements.txt
openai>=1.0.0
python-telegram-bot>=20.0
pytesseract>=0.3.10
Pillow>=9.0.0
```

### **3. Module Dependencies:**
Thêm vào `__manifest__.py` của từng module:
```python
'depends': ['base', 'mail', 'calendar', 'google_calendar'],  # Thêm google_calendar
'external_dependencies': {
    'python': ['openai', 'telegram', 'pytesseract'],
},
```

---

## ❓ **CÂU HỎI THƯỜNG GẶP**

**Q: Code hiện tại đã đủ chưa?**
A: MỨC 1 đã đủ, MỨC 2 cơ bản, MỨC 3 cần bổ sung theo hướng dẫn trên.

**Q: Cần học gì thêm?**
A: 
- Odoo ORM (models, fields, inheritance)
- Python basics (API calls, try-except)
- XML views (form, tree, action buttons)

**Q: Có thể dùng AI khác thay OpenAI không?**
A: Có! Thay `openai.ChatCompletion.create()` bằng:
- Gemini: `google.generativeai.GenerativeModel()`
- Local LLM: `ollama`, `llama-cpp-python`

**Q: Telegram bắt buộc không?**
A: Không! Có thể dùng:
- Email (đã có sẵn trong Odoo)
- SMS (module `sms`)
- Push notification (module `web_push_notification`)

---

## 📚 **TÀI LIỆU THAM KHẢO**

1. **Odoo Documentation**: https://www.odoo.com/documentation/15.0/
2. **Odoo API External**: https://www.odoo.com/documentation/15.0/developer/reference/external_api.html
3. **OpenAI API**: https://platform.openai.com/docs
4. **Telegram Bot API**: https://core.telegram.org/bots/api
5. **Tesseract OCR**: https://github.com/tesseract-ocr/tesseract

---

## 👨‍💻 **HỖ TRỢ**

Nếu gặp khó khăn:
1. Kiểm tra log: `C:\odoo15\odoo-live.err`
2. Debug mode: Thêm `--log-level=debug` khi chạy Odoo
3. Test từng chức năng nhỏ trước khi tích hợp

---

**Chúc may mắn với đề tài! 🎉**
