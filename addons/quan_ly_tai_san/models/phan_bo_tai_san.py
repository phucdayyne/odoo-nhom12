# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime
from odoo.exceptions import ValidationError

class PhanBoTaiSan(models.Model):
    """Model quản lý phân bổ/cấp phát tài sản cho nhân viên"""
    _name = 'phan_bo_tai_san'
    _description = 'Phân Bổ Tài Sản'
    _rec_name = 'ma_phan_bo'
    _order = 'ngay_cap_phat desc'

    # Thông tin cơ bản
    ma_phan_bo = fields.Char('Mã Phân Bổ', required=True, unique=True, index=True)
    tai_san_id = fields.Many2one('tai_san', 'Tài Sản', required=True, ondelete='cascade')
    nhan_vien_id = fields.Many2one('nhan_vien', 'Nhân Viên', required=True, ondelete='restrict')

    # Thông tin phân bổ
    ngay_cap_phat = fields.Date('Ngày Cấp Phát', required=True, default=fields.Date.today)
    ngay_ket_thuc = fields.Date('Ngày Kết Thúc Sử Dụng')
    ly_do_cap_phat = fields.Text('Lý Do Cấp Phát')
    ly_do_hoan_tra = fields.Text('Lý Do Hoàn Trả')

    # Trang thái
    trang_thai = fields.Selection([
        ('dang_su_dung', 'Đang Sử Dụng'),
        ('dang_hoan_tra', 'Đang Hoàn Trả'),
        ('da_hoan_tra', 'Đã Hoàn Trả'),
    ], 'Trạng Thái', default='dang_su_dung', required=True)

    # Thông tin bảo hiểm
    co_bao_hiem = fields.Boolean('Có Bảo Hiểm')
    so_bao_hiem = fields.Char('Số Bảo Hiểm')
    ngay_het_hieu_luc = fields.Date('Ngày Hết Hiệu Lực Bảo Hiểm')

    # Ghi chú
    ghi_chu = fields.Text('Ghi Chú')

    _sql_constraints = [
        ('ma_phan_bo_unique', 'unique(ma_phan_bo)', 'Mã phân bổ phải là duy nhất!'),
    ]

    @api.constrains('ngay_cap_phat', 'ngay_ket_thuc')
    def _check_ngay_phan_bo(self):
        """Kiểm tra ngày cấp phát không được sau ngày kết thúc"""
        for record in self:
            if record.ngay_ket_thuc and record.ngay_cap_phat > record.ngay_ket_thuc:
                raise ValidationError('Ngày cấp phát không thể sau ngày kết thúc!')

    @api.onchange('ngay_ket_thuc')
    def _onchange_ngay_ket_thuc(self):
        """Tự động cập nhật trạng thái khi chọn ngày kết thúc"""
        if self.ngay_ket_thuc:
            self.trang_thai = 'da_hoan_tra'

    def action_set_dang_su_dung(self):
        """Đặt trang thái thành Đang Sử Dụng"""
        self.write({'trang_thai': 'dang_su_dung'})

    def action_set_dang_hoan_tra(self):
        """Đặt trang thái thành Đang Hoàn Trả"""
        self.write({'trang_thai': 'dang_hoan_tra'})
