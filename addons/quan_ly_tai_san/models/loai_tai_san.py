# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime

class LoaiTaiSan(models.Model):
    """Model quản lý loại/danh mục tài sản"""
    _name = 'loai_tai_san'
    _description = 'Loại Tài Sản'
    _rec_name = 'ten_loai'

    ten_loai = fields.Char('Tên Loại Tài Sản', required=True, index=True)
    mo_ta = fields.Text('Mô Tả')
    ma_loai = fields.Char('Mã Loại', required=True, unique=True)
    tieu_chuan = fields.Text('Tiêu Chuẩn/Thông Số Kỹ Thuật')
    ghi_chu = fields.Text('Ghi Chú')

    tai_san_ids = fields.One2many('tai_san', 'loai_tai_san_id', 'Danh Sách Tài Sản')
    so_luong_tai_san = fields.Integer('Số Lượng Tài Sản', compute='_compute_so_luong', store=True)

    _sql_constraints = [
        ('ma_loai_unique', 'unique(ma_loai)', 'Mã loại tài sản phải là duy nhất!'),
    ]

    @api.depends('tai_san_ids')
    def _compute_so_luong(self):
        for record in self:
            record.so_luong_tai_san = len(record.tai_san_ids)
