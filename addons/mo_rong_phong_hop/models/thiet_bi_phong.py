# -*- coding: utf-8 -*-

from odoo import models, fields, api

class ThietBiPhong(models.Model):
    """Model quản lý thiết bị trong phòng"""
    _name = 'thiet_bi_phong'
    _description = 'Thiết Bị Phòng Họp'
    _rec_name = 'ten_thiet_bi'

    # Thông tin cơ bản
    ma_thiet_bi = fields.Char('Mã Thiết Bị', required=True, index=True)
    ten_thiet_bi = fields.Char('Tên Thiết Bị', required=True)
    phong_hop_id = fields.Many2one('tai_san', 'Phòng Họp', domain="[('is_phong_hop', '=', True)]", required=True, ondelete='cascade')

    # Tham chiếu tới tài sản (nếu có)
    tai_san_id = fields.Many2one('tai_san', 'Tài Sản Liên Kết')
    
    # Thông tin chi tiết
    loai_thiet_bi = fields.Selection([
        ('chieu', 'Máy Chiếu'),
        ('dien_thoai', 'Điện Thoại/Điện Thoại Hội Nghị'),
        ('may_tinh', 'Máy Tính'),
        ('bang_tuong', 'Bảng Treo Tường'),
        ('micro', 'Microphone'),
        ('hop_am_thanh', 'Hộp Âm Thanh'),
        ('do_huong', 'Đô Họng/Tủ Rượu'),
        ('khac', 'Khác'),
    ], 'Loại Thiết Bị', required=True)
    mo_ta = fields.Text('Mô Tả')
    hang_sx = fields.Char('Hãng Sản Xuất')
    model = fields.Char('Model')

    # Trang thái
    trang_thai = fields.Selection([
        ('tot', 'Tốt'),
        ('can_sua', 'Cần Sửa'),
        ('hong', 'Hỏng'),
    ], 'Trạng Thái', default='tot', required=True)

    ngay_thay_the = fields.Date('Ngày Thay Thế Gần Nhất')

    # Ghi chú
    ghi_chu = fields.Text('Ghi Chú')

    _sql_constraints = [
        ('ma_thiet_bi_unique', 'unique(ma_thiet_bi)', 'Mã thiết bị phải là duy nhất!'),
    ]
