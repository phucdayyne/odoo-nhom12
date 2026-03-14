# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime
from odoo.exceptions import ValidationError

class TaiSan(models.Model):
    """Model quản lý tài sản cụ thể"""
    _name = 'tai_san'
    _description = 'Tài Sản'
    _rec_name = 'ten_tai_san'
    _order = 'ngay_tao desc'

    # Thông tin cơ bản
    ma_tai_san = fields.Char('Mã Tài Sản', required=True, index=True)
    ten_tai_san = fields.Char('Tên Tài Sản', required=True)
    loai_tai_san_id = fields.Many2one('loai_tai_san', 'Loại Tài Sản', required=True, ondelete='restrict')
    mo_ta = fields.Text('Mô Tả Chi Tiết')

    # Thông tin giá trị
    gia_trinh_ban_dau = fields.Float('Giá Trị Ban Đầu', required=True)
    gia_tri_hien_tai = fields.Float('Giá Trị Hiện Tại', compute='_compute_gia_tri_hien_tai', store=True)
    tien_te = fields.Selection([
        ('vnd', 'VND (Đồng Việt Nam)'),
        ('usd', 'USD (Đô La Mỹ)'),
        ('eur', 'EUR (Euro)'),
    ], 'Tiền Tệ', default='vnd')

    # Phân loại mở rộng
    is_phong_hop = fields.Boolean('Là Phòng Họp', default=False)
    suc_chua = fields.Integer('Sức Chứa (Người)', default=0)

    # Thông tin vật lý
    kich_thuoc = fields.Char('Kích Thước')
    trong_luong = fields.Float('Trọng Lượng (kg)')
    mau_sac = fields.Char('Màu Sắc')
    hang_sx = fields.Char('Hãng Sản Xuất')
    model = fields.Char('Model/Phiên Bản')
    so_hieu_may = fields.Char('Số Hiệu Máy')

    # Thông tin quản lý
    ngay_mua = fields.Date('Ngày Mua', required=True)
    ngay_tao = fields.Date('Ngày Tạo Record', default=fields.Date.today)
    han_bao_hanh = fields.Date('Hạn Bảo Hành')
    dia_diem_dat = fields.Char('Địa Điểm Đặt')

    # Trang thái
    trang_thai = fields.Selection([
        ('new', 'Mới'),
        ('dang_su_dung', 'Đang Sử Dụng'),
        ('bao_tri', 'Bảo Trì'),
        ('hao_mon', 'Hao Mòn'),
        ('huy', 'Hủy'),
    ], 'Trạng Thái', default='new', required=True)

    # Quan hệ
    phan_bo_ids = fields.One2many('phan_bo_tai_san', 'tai_san_id', 'Lịch Sử Phân Bổ')
    nhan_vien_hien_tai_id = fields.Many2one('hr.employee', 'Nhân Viên Hiện Tại', compute='_compute_nhan_vien_hien_tai', store=True)
    lich_su_ids = fields.One2many('lich_su_tai_san', 'tai_san_id', 'Lịch Sử Sử Dụng')

    # Ghi chú
    ghi_chu = fields.Text('Ghi Chú')
    anh_tai_san = fields.Binary('Ảnh Tài Sản')

    _sql_constraints = [
        ('ma_tai_san_unique', 'unique(ma_tai_san)', 'Mã tài sản phải là duy nhất!'),
    ]

    @api.depends('gia_trinh_ban_dau')
    def _compute_gia_tri_hien_tai(self):
        """Tính giá trị hiện tại dựa trên trang thái"""
        for record in self:
            # TODO: Có thể thêm logic khấu hao ở đây
            record.gia_tri_hien_tai = record.gia_trinh_ban_dau

    @api.depends('phan_bo_ids')
    def _compute_nhan_vien_hien_tai(self):
        """Tìm nhân viên hiện tại sử dụng tài sản"""
        for record in self:
            # Tìm phân bổ mới nhất và chưa kết thúc
            phan_bo_hien_tai = record.phan_bo_ids.filtered(lambda x: not x.ngay_ket_thuc)
            if phan_bo_hien_tai:
                record.nhan_vien_hien_tai_id = phan_bo_hien_tai[-1].nhan_vien_id
            else:
                record.nhan_vien_hien_tai_id = False

    @api.constrains('ngay_mua', 'ngay_tao')
    def _check_ngay_mua(self):
        """Kiểm tra ngày mua không được sau ngày tạo"""
        for record in self:
            if record.ngay_mua > record.ngay_tao:
                raise ValidationError('Ngày mua không thể sau ngày tạo record!')

    def action_set_dang_su_dung(self):
        """Đặt trang thái thành Đang Sử Dụng"""
        self.write({'trang_thai': 'dang_su_dung'})

    def action_set_bao_tri(self):
        """Đặt trang thái thành Bảo Trì"""
        self.write({'trang_thai': 'bao_tri'})

    def action_set_huy(self):
        """Đặt trang thái thành Hủy"""
        self.write({'trang_thai': 'huy'})

    def action_view_phan_bo(self):
        """Xem danh sách phân bổ"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Phân Bổ Tài Sản',
            'res_model': 'phan_bo_tai_san',
            'view_mode': 'tree,form',
            'domain': [('tai_san_id', '=', self.id)],
        }

    def action_view_lich_su(self):
        """Xem lịch sử tài sản"""
        return {
            'type': 'ir.actions.act_window',
            'name': 'Lịch Sử Tài Sản',
            'res_model': 'lich_su_tai_san',
            'view_mode': 'tree,form',
            'domain': [('tai_san_id', '=', self.id)],
        }
