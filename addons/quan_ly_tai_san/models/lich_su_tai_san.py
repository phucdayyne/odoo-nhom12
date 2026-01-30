# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime

class LichSuTaiSan(models.Model):
    """Model quản lý lịch sử bảo trì/sửa chữa tài sản"""
    _name = 'lich_su_tai_san'
    _description = 'Lịch Sử Tài Sản'
    _rec_name = 'ma_lich_su'
    _order = 'ngay_tao desc'

    # Thông tin cơ bản
    ma_lich_su = fields.Char('Mã Lịch Sử', required=True, unique=True, index=True)
    tai_san_id = fields.Many2one('tai_san', 'Tài Sản', required=True, ondelete='cascade')
    ngay_tao = fields.Date('Ngày Tạo', default=fields.Date.today, required=True)

    # Loại hoạt động
    loai_hoat_dong = fields.Selection([
        ('bao_tri', 'Bảo Trì'),
        ('sua_chua', 'Sửa Chữa'),
        ('nang_cap', 'Nâng Cấp'),
        ('thanh_tra', 'Thanh Tra'),
        ('khac', 'Khác'),
    ], 'Loại Hoạt Động', required=True)

    # Thông tin chi tiết
    mo_ta = fields.Text('Mô Tả Hoạt Động', required=True)
    don_vi_thuc_hien = fields.Char('Đơn Vị Thực Hiện')
    chi_phi = fields.Float('Chi Phí (nếu có)')
    tien_te = fields.Selection([
        ('vnd', 'VND (Đồng Việt Nam)'),
        ('usd', 'USD (Đô La Mỹ)'),
        ('eur', 'EUR (Euro)'),
    ], 'Tiền Tệ', default='vnd')

    # Kết quả
    ket_qua = fields.Selection([
        ('thanh_cong', 'Thành Công'),
        ('that_bai', 'Thất Bại'),
        ('dang_thuc_hien', 'Đang Thực Hiện'),
    ], 'Kết Quả', default='thanh_cong', required=True)

    # Ghi chú
    ghi_chu = fields.Text('Ghi Chú')
    tep_dinh_kem = fields.Binary('Tệp Đính Kèm')
    ten_tep = fields.Char('Tên Tệp')

    _sql_constraints = [
        ('ma_lich_su_unique', 'unique(ma_lich_su)', 'Mã lịch sử phải là duy nhất!'),
    ]
