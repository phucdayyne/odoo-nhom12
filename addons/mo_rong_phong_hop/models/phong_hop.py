# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class PhongHop(models.Model):
    """Model quản lý phòng họp"""
    _name = 'phong_hop'
    _description = 'Phòng Họp'
    _rec_name = 'ten_phong'

    # Thông tin cơ bản
    ma_phong = fields.Char('Mã Phòng', required=True, unique=True, index=True)
    ten_phong = fields.Char('Tên Phòng', required=True)
    mo_ta = fields.Text('Mô Tả')
    tang = fields.Integer('Tầng')
    vi_tri = fields.Char('Vị Trí Chi Tiết')

    # Thông tin vật lý
    kich_thuoc = fields.Char('Kích Thước (m²)')
    so_cho_ngoi = fields.Integer('Số Chỗ Ngồi', required=True)
    loai_phong = fields.Selection([
        ('hop_len', 'Phòng Họp Lớn'),
        ('hop_nho', 'Phòng Họp Nhỏ'),
        ('dao_tao', 'Phòng Đào Tạo'),
        ('thao_luan', 'Phòng Thảo Luận'),
        ('hop_bd', 'Phòng Họp Ban Điều Hành'),
    ], 'Loại Phòng', required=True)

    # Thiết bị & Tiện ích
    thiet_bi_phong_ids = fields.One2many('thiet_bi_phong', 'phong_hop_id', 'Danh Sách Thiết Bị')
    co_may_chieu = fields.Boolean('Có Máy Chiếu')
    co_ban_phim_longkey = fields.Boolean('Có Bàn Phím Longkey')
    co_wifi = fields.Boolean('Có WiFi')
    co_dieu_hoa = fields.Boolean('Có Điều Hòa')
    co_cong_suat_dien = fields.Boolean('Có Công Suất Điện Đủ')
    mo_ta_tien_ich = fields.Text('Mô Tả Tiện Ích')

    # Trang thái
    trang_thai = fields.Selection([
        ('hoat_dong', 'Hoạt Động'),
        ('dang_sua_chua', 'Đang Sửa Chữa'),
        ('khong_su_dung', 'Không Sử Dụng'),
    ], 'Trạng Thái', default='hoat_dong', required=True)

    # Quan hệ
    dat_phong_ids = fields.One2many('dat_phong', 'phong_hop_id', 'Lịch Đặt Phòng')
    so_lan_dat = fields.Integer('Số Lần Đặt', compute='_compute_so_lan_dat', store=True)
    so_lan_huy = fields.Integer('Số Lần Hủy', compute='_compute_so_lan_huy', store=True)

    # Ghi chú
    ghi_chu = fields.Text('Ghi Chú')
    anh_phong = fields.Binary('Ảnh Phòng')
    sdt_lien_he = fields.Char('Số Điện Thoại Liên Hệ')
    email_lien_he = fields.Char('Email Liên Hệ')

    _sql_constraints = [
        ('ma_phong_unique', 'unique(ma_phong)', 'Mã phòng phải là duy nhất!'),
        ('so_cho_ngoi_positive', 'check(so_cho_ngoi > 0)', 'Số chỗ ngồi phải lớn hơn 0!'),
    ]

    @api.depends('dat_phong_ids')
    def _compute_so_lan_dat(self):
        for record in self:
            record.so_lan_dat = len(record.dat_phong_ids.filtered(lambda x: x.trang_thai != 'huy'))

    @api.depends('dat_phong_ids')
    def _compute_so_lan_huy(self):
        for record in self:
            record.so_lan_huy = len(record.dat_phong_ids.filtered(lambda x: x.trang_thai == 'huy'))

    def action_view_dat_phong(self):
        """Xem danh sách đặt phòng"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Lịch Đặt Phòng',
            'res_model': 'dat_phong',
            'view_mode': 'tree,form',
            'domain': [('phong_hop_id', '=', self.id)],
        }
