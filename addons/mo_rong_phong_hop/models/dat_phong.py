# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)

class DatPhong(models.Model):
    """Model quản lý đặt phòng họp"""
    _name = 'dat_phong'
    _description = 'Đặt Phòng Họp'
    _rec_name = 'ma_dat_phong'
    _order = 'ngay_bat_dau desc'
    _inherit = ['mail.thread', 'mail.activity.mixin']  # Thêm chatter và activities

    # Thông tin cơ bản
    ma_dat_phong = fields.Char('Mã Đặt Phòng', required=True, unique=True, index=True)
    phong_hop_id = fields.Many2one('phong_hop', 'Phòng Họp', required=True, ondelete='restrict')

    # Thông tin thời gian
    ngay_bat_dau = fields.Datetime('Thời Gian Bắt Đầu', required=True)
    ngay_ket_thuc = fields.Datetime('Thời Gian Kết Thúc', required=True)
    
    # Thông tin cuộc họp
    tieu_de_hop = fields.Char('Tiêu Đề Cuộc Họp', required=True)
    mo_ta = fields.Text('Mô Tả Chi Tiết')
    loai_hop = fields.Selection([
        ('hop_binh_thuong', 'Họp Bình Thường'),
        ('tap_huan', 'Tập Huấn/Đào Tạo'),
        ('hop_ban', 'Họp Ban/Hội Đồng'),
        ('workshop', 'Workshop'),
        ('khac', 'Khác'),
    ], 'Loại Họp', default='hop_binh_thuong', required=True)

    # Người tham gia
    nhan_vien_to_chuc_id = fields.Many2one('nhan_vien', 'Nhân Viên Tổ Chức', required=True, ondelete='restrict')
    danh_sach_tham_du_ids = fields.Many2many('nhan_vien', 'dat_phong_nhan_vien_rel', 'dat_phong_id', 'nhan_vien_id', 'Danh Sách Nhân Viên Tham Dự')
    so_luong_du_kien = fields.Integer('Số Lượng Dự Kiến', compute='_compute_so_luong_du_kien', store=True)

    # Thiết bị cần sử dụng
    thiet_bi_can_su_dung = fields.Many2many('thiet_bi_phong', 'dat_phong_thiet_bi_rel', 'dat_phong_id', 'thiet_bi_id', 'Thiết Bị Cần Sử Dụng')

    # Trang thái
    trang_thai = fields.Selection([
        ('tao_moi', 'Tạo Mới'),
        ('xac_nhan', 'Xác Nhận'),
        ('da_hoan_thanh', 'Đã Hoàn Thành'),
        ('huy', 'Hủy'),
    ], 'Trạng Thái', default='tao_moi', required=True)

    # Ghi chú & Yêu cầu đặc biệt
    yeu_cau_dac_biet = fields.Text('Yêu Cầu Đặc Biệt')
    ghi_chu = fields.Text('Ghi Chú')

    # Calendar event reference
    calendar_event_id = fields.Many2one('calendar.event', 'Sự Kiện Calendar', ondelete='set null')

    _sql_constraints = [
        ('ma_dat_phong_unique', 'unique(ma_dat_phong)', 'Mã đặt phòng phải là duy nhất!'),
    ]

    @api.constrains('ngay_bat_dau', 'ngay_ket_thuc')
    def _check_ngay_dat(self):
        """Kiểm tra thời gian"""
        for record in self:
            if record.ngay_bat_dau >= record.ngay_ket_thuc:
                raise ValidationError('Thời gian bắt đầu phải trước thời gian kết thúc!')
            # Chỉ chặn thời gian quá khứ khi đã xác nhận/hoàn thành
            if record.trang_thai in ('xac_nhan', 'da_hoan_thanh') and record.ngay_bat_dau < fields.Datetime.now():
                raise ValidationError('Không thể đặt phòng cho thời gian trong quá khứ!')

    @api.constrains('phong_hop_id', 'ngay_bat_dau', 'ngay_ket_thuc')
    def _check_conflict_dat_phong(self):
        """Kiểm tra xung đột đặt phòng"""
        for record in self:
            # Tìm các đặt phòng khác có cùng phòng và thời gian trùng
            conflicts = self.env['dat_phong'].search([
                ('phong_hop_id', '=', record.phong_hop_id.id),
                ('id', '!=', record.id),
                ('trang_thai', '!=', 'huy'),
                ('ngay_bat_dau', '<', record.ngay_ket_thuc),
                ('ngay_ket_thuc', '>', record.ngay_bat_dau),
            ])
            if conflicts:
                raise ValidationError(f'Phòng {record.phong_hop_id.ten_phong} đã có đặt phòng trong khoảng thời gian này!')

    @api.depends('danh_sach_tham_du_ids')
    def _compute_so_luong_du_kien(self):
        for record in self:
            record.so_luong_du_kien = len(record.danh_sach_tham_du_ids)

    @api.onchange('ngay_bat_dau', 'ngay_ket_thuc', 'tieu_de_hop', 'nhan_vien_to_chuc_id')
    def _onchange_create_calendar_event(self):
        """Tự động tạo calendar event khi có thay đổi"""
        if self.ngay_bat_dau and self.ngay_ket_thuc and self.tieu_de_hop:
            if not self.calendar_event_id:
                # Chỉ tạo khi lưu record
                pass

    def action_xac_nhan(self):
        """Xác nhận đặt phòng - Tự động tạo Calendar Event và gửi email"""
        for record in self:
            if record.ngay_bat_dau < fields.Datetime.now():
                raise ValidationError('Không thể đặt phòng cho thời gian trong quá khứ!')
        self.trang_thai = 'xac_nhan'
        self._tao_calendar_event()
        self._gui_email_thong_bao()

    def action_hoan_thanh(self):
        """Đánh dấu cuộc họp đã hoàn thành"""
        self.trang_thai = 'da_hoan_thanh'

    def action_huy(self):
        """Hủy đặt phòng"""
        self.trang_thai = 'huy'
        if self.calendar_event_id:
            self.calendar_event_id.unlink()

    def _tao_calendar_event(self):
        """Tạo calendar event tự động - Tích hợp với Google Calendar"""
        for record in self:
            if not record.calendar_event_id:
                # Tạo attendees từ danh sách tham dự
                attendee_ids = []
                for nhan_vien in record.danh_sach_tham_du_ids:
                    partner = self._get_or_create_partner_from_nhan_vien(nhan_vien)
                    if partner:
                        attendee_ids.append(partner.id)
                
                # Thêm người tổ chức
                organizer_id = False
                organizer_partner = self._get_or_create_partner_from_nhan_vien(record.nhan_vien_to_chuc_id)
                if record.nhan_vien_to_chuc_id and hasattr(record.nhan_vien_to_chuc_id, 'user_id') and record.nhan_vien_to_chuc_id.user_id:
                    organizer_id = record.nhan_vien_to_chuc_id.user_id.id
                if organizer_partner:
                    attendee_ids.append(organizer_partner.id)

                event_vals = {
                    'name': f"📅 {record.tieu_de_hop}",
                    'start': record.ngay_bat_dau,
                    'stop': record.ngay_ket_thuc,
                    'description': f"""
<strong>Loại họp:</strong> {dict(record._fields['loai_hop'].selection).get(record.loai_hop)}<br/>
<strong>Phòng họp:</strong> {record.phong_hop_id.ten_phong} (Tầng {record.phong_hop_id.tang})<br/>
<strong>Số chỗ ngồi:</strong> {record.phong_hop_id.so_cho_ngoi} người<br/>
<strong>Số người dự kiến:</strong> {record.so_luong_du_kien} người<br/>
<br/>
<strong>Mô tả:</strong><br/>
{record.mo_ta or 'Không có'}
<br/>
<strong>Yêu cầu đặc biệt:</strong><br/>
{record.yeu_cau_dac_biet or 'Không có'}
                    """,
                    'location': f"{record.phong_hop_id.ten_phong} - Tầng {record.phong_hop_id.tang}",
                    'partner_ids': [(6, 0, list(set(attendee_ids)))],  # Remove duplicates
                    'user_id': organizer_id,
                    'alarm_ids': [(0, 0, {
                        'name': 'Nhắc nhở trước 15 phút',
                        'alarm_type': 'notification',
                        'duration': 15,
                        'interval': 'minutes',
                        'duration_minutes': 15,
                    })],
                }
                
                event = self.env['calendar.event'].create(event_vals)
                record.calendar_event_id = event.id
                
                _logger.info(f"✅ Đã tạo Calendar Event cho đặt phòng {record.ma_dat_phong}")

    def _get_or_create_partner_from_nhan_vien(self, nhan_vien):
        """Lấy hoặc tạo res.partner từ nhan_vien nếu không có user_id"""
        if not nhan_vien:
            return False
        if hasattr(nhan_vien, 'user_id') and nhan_vien.user_id and nhan_vien.user_id.partner_id:
            return nhan_vien.user_id.partner_id
        if hasattr(nhan_vien, 'email') and nhan_vien.email:
            partner = self.env['res.partner'].search([('email', '=', nhan_vien.email)], limit=1)
            if partner:
                return partner
            name = f"{nhan_vien.ho_ten_dem or ''} {nhan_vien.ten or ''}".strip()
            return self.env['res.partner'].create({
                'name': name or 'Nhân viên',
                'email': nhan_vien.email,
            })
        return False
    
    def _gui_email_thong_bao(self):
        """Gửi email thông báo khi đặt phòng được xác nhận"""
        for record in self:
            try:
                template = self.env.ref('mo_rong_phong_hop.email_template_dat_phong_xac_nhan', raise_if_not_found=False)
                
                email_to = False
                if record.nhan_vien_to_chuc_id:
                    if hasattr(record.nhan_vien_to_chuc_id, 'email') and record.nhan_vien_to_chuc_id.email:
                        email_to = record.nhan_vien_to_chuc_id.email
                    elif hasattr(record.nhan_vien_to_chuc_id, 'user_id') and record.nhan_vien_to_chuc_id.user_id and record.nhan_vien_to_chuc_id.user_id.partner_id.email:
                        email_to = record.nhan_vien_to_chuc_id.user_id.partner_id.email

                if template and email_to:
                    template.send_mail(record.id, force_send=True, email_values={'email_to': email_to})
                    _logger.info(f"📧 Đã gửi email xác nhận đặt phòng {record.ma_dat_phong}")
                elif template and not email_to:
                    _logger.warning(f"⚠️ Người tổ chức {record.nhan_vien_to_chuc_id.ho_ten_dem} {record.nhan_vien_to_chuc_id.ten} không có email!")
                else:
                    _logger.warning("⚠️ Email template chưa được tạo!")
            except Exception as e:
                _logger.error(f"❌ Lỗi khi gửi email: {str(e)}")

    def action_create_ai_summarization(self):
        """Tạo tóm tắt AI từ mô tả cuộc họp"""
        for record in self:
            if not record.mo_ta:
                raise ValidationError('Mô tả cuộc họp không được để trống!')
            
            ai_summary = self.env['ai.summarization'].create_from_dat_phong(record.id)
            
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'ai.summarization',
                'res_id': ai_summary.id,
                'view_mode': 'form',
                'target': 'new',
            }

    def action_send_telegram_reminder(self):
        """Gửi nhắc nhở qua Telegram"""
        for record in self:
            if not record.nhan_vien_to_chuc_id:
                raise ValidationError('Vui lòng chọn nhân viên tổ chức!')
            
            noi_dung = f"""
📅 <b>Nhắc Nhở Cuộc Họp</b>

<b>Tiêu đề:</b> {record.tieu_de_hop}
<b>Phòng:</b> {record.phong_hop_id.ten_phong}
<b>Thời gian:</b> {record.ngay_bat_dau.strftime('%d/%m/%Y %H:%M')} - {record.ngay_ket_thuc.strftime('%H:%M')}
<b>Số người dự kiến:</b> {record.so_luong_du_kien}

{record.yeu_cau_dac_biet or ''}
"""
            
            notification = self.env['telegram.notification'].create_notification(
                record.id,
                record.nhan_vien_to_chuc_id.id,
                'nhan_chim_cuoc_hop',
                noi_dung
            )
            
            notification.action_gui_telegram()
            
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'telegram.notification',
                'res_id': notification.id,
                'view_mode': 'form',
                'target': 'new',
            }

