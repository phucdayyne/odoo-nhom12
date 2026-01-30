# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime, timedelta


class PhongHopDashboard(models.Model):
    _name = 'phong_hop.dashboard'
    _description = 'Dashboard Thống Kê Phòng Họp'
    _auto = False  # Không tạo bảng database

    # Fields for statistics
    phong_hop_id = fields.Many2one('phong_hop', string='Phòng Họp')
    tong_cuoc_hop = fields.Integer(string='Tổng Cuộc Họp')
    thoi_gian_su_dung = fields.Float(string='Thời Gian Sử Dụng (giờ)')
    ty_le_su_dung = fields.Float(string='Tỷ Lệ Sử Dụng (%)')
    so_nguoi_trung_binh = fields.Float(string='Số Người Trung Bình')
    
    # Time filters
    thang = fields.Integer(string='Tháng')
    nam = fields.Integer(string='Năm')
    
    def init(self):
        """Create SQL view for dashboard statistics"""
        tools = self.env['ir.model'].search([])  # Import tools
        from odoo import tools
        
        tools.drop_view_if_exists(self.env.cr, 'phong_hop_dashboard')
        
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW phong_hop_dashboard AS (
                SELECT 
                    ROW_NUMBER() OVER (ORDER BY ph.id, 
                        EXTRACT(MONTH FROM dp.ngay_bat_dau), 
                        EXTRACT(YEAR FROM dp.ngay_bat_dau)) as id,
                    ph.id as phong_hop_id,
                    COUNT(dp.id) as tong_cuoc_hop,
                    COALESCE(SUM(EXTRACT(EPOCH FROM (dp.ngay_ket_thuc - dp.ngay_bat_dau))/3600), 0) as thoi_gian_su_dung,
                    COALESCE(AVG(dp.so_luong_du_kien), 0) as so_nguoi_trung_binh,
                    EXTRACT(MONTH FROM dp.ngay_bat_dau)::integer as thang,
                    EXTRACT(YEAR FROM dp.ngay_bat_dau)::integer as nam,
                    CASE 
                        WHEN COUNT(dp.id) > 0 THEN 
                            (SUM(EXTRACT(EPOCH FROM (dp.ngay_ket_thuc - dp.ngay_bat_dau))/3600) / 
                            (30 * 8) * 100)  -- Giả sử làm việc 8h/ngày, 30 ngày/tháng
                        ELSE 0 
                    END as ty_le_su_dung
                FROM 
                    phong_hop ph
                LEFT JOIN 
                    dat_phong dp ON dp.phong_hop_id = ph.id 
                    AND dp.trang_thai IN ('da_xac_nhan', 'dang_dien_ra', 'hoan_thanh')
                GROUP BY 
                    ph.id, 
                    EXTRACT(MONTH FROM dp.ngay_bat_dau),
                    EXTRACT(YEAR FROM dp.ngay_bat_dau)
            )
        """)


class DatPhongReport(models.Model):
    """Model for meeting booking reports"""
    _name = 'dat_phong.report'
    _description = 'Báo Cáo Đặt Phòng'
    _auto = False
    _order = 'ngay_bat_dau desc'

    # Fields
    id = fields.Integer(string='ID', readonly=True)
    ma_dat_phong = fields.Char(string='Mã Đặt Phòng', readonly=True)
    tieu_de_hop = fields.Char(string='Tiêu Đề', readonly=True)
    phong_hop_id = fields.Many2one('phong_hop', string='Phòng Họp', readonly=True)
    nhan_vien_to_chuc_id = fields.Many2one('nhan_vien', string='Người Tổ Chức', readonly=True)
    ngay_bat_dau = fields.Datetime(string='Ngày Bắt Đầu', readonly=True)
    ngay_ket_thuc = fields.Datetime(string='Ngày Kết Thúc', readonly=True)
    so_luong_du_kien = fields.Integer(string='Số Người', readonly=True)
    loai_hop = fields.Selection([
        ('hop_binh_thuong', 'Họp Bình Thường'),
        ('tap_huan', 'Tập Huấn/Đào Tạo'),
        ('hop_ban', 'Họp Ban/Hội Đồng'),
        ('workshop', 'Workshop'),
        ('khac', 'Khác')
    ], string='Loại Họp', readonly=True)
    trang_thai = fields.Selection([
        ('tao_moi', 'Tạo Mới'),
        ('da_xac_nhan', 'Đã Xác Nhận'),
        ('dang_dien_ra', 'Đang Diễn Ra'),
        ('hoan_thanh', 'Hoàn Thành'),
        ('huy', 'Hủy')
    ], string='Trạng Thái', readonly=True)
    thoi_luong = fields.Float(string='Thời Lượng (giờ)', readonly=True)
    thang = fields.Integer(string='Tháng', readonly=True)
    nam = fields.Integer(string='Năm', readonly=True)
    
    def init(self):
        """Create SQL view for booking reports"""
        from odoo import tools
        
        tools.drop_view_if_exists(self.env.cr, 'dat_phong_report')
        
        self.env.cr.execute("""
            CREATE OR REPLACE VIEW dat_phong_report AS (
                SELECT 
                    dp.id as id,
                    dp.ma_dat_phong,
                    dp.tieu_de_hop,
                    dp.phong_hop_id,
                    dp.nhan_vien_to_chuc_id,
                    dp.ngay_bat_dau,
                    dp.ngay_ket_thuc,
                    dp.so_luong_du_kien,
                    dp.loai_hop,
                    dp.trang_thai,
                    EXTRACT(EPOCH FROM (dp.ngay_ket_thuc - dp.ngay_bat_dau))/3600 as thoi_luong,
                    EXTRACT(MONTH FROM dp.ngay_bat_dau)::integer as thang,
                    EXTRACT(YEAR FROM dp.ngay_bat_dau)::integer as nam
                FROM 
                    dat_phong dp
            )
        """)


class PhongHopKPI(models.TransientModel):
    """Transient model for real-time KPIs"""
    _name = 'phong_hop.kpi'
    _description = 'KPI Phòng Họp'

    # KPI Fields
    tong_phong = fields.Integer(string='Tổng Số Phòng', compute='_compute_kpis')
    phong_dang_su_dung = fields.Integer(string='Đang Sử Dụng', compute='_compute_kpis')
    cuoc_hop_hom_nay = fields.Integer(string='Cuộc Họp Hôm Nay', compute='_compute_kpis')
    cuoc_hop_tuan_nay = fields.Integer(string='Cuộc Họp Tuần Này', compute='_compute_kpis')
    cuoc_hop_thang_nay = fields.Integer(string='Cuộc Họp Tháng Này', compute='_compute_kpis')
    sap_dien_ra = fields.Integer(string='Sắp Diễn Ra', compute='_compute_kpis')
    ty_le_su_dung_trung_binh = fields.Float(string='Tỷ Lệ Sử Dụng TB (%)', compute='_compute_kpis')
    
    @api.depends()
    def _compute_kpis(self):
        for record in self:
            # Tổng số phòng
            record.tong_phong = self.env['phong_hop'].search_count([])
            
            # Phòng đang sử dụng (có cuộc họp đang diễn ra)
            now = fields.Datetime.now()
            record.phong_dang_su_dung = self.env['dat_phong'].search_count([
                ('ngay_bat_dau', '<=', now),
                ('ngay_ket_thuc', '>=', now),
                ('trang_thai', 'in', ['da_xac_nhan', 'dang_dien_ra'])
            ])
            
            # Cuộc họp hôm nay
            today_start = datetime.combine(datetime.now().date(), datetime.min.time())
            today_end = datetime.combine(datetime.now().date(), datetime.max.time())
            record.cuoc_hop_hom_nay = self.env['dat_phong'].search_count([
                ('ngay_bat_dau', '>=', today_start),
                ('ngay_bat_dau', '<=', today_end),
                ('trang_thai', '!=', 'huy')
            ])
            
            # Cuộc họp tuần này
            week_start = datetime.now() - timedelta(days=datetime.now().weekday())
            week_end = week_start + timedelta(days=6, hours=23, minutes=59, seconds=59)
            record.cuoc_hop_tuan_nay = self.env['dat_phong'].search_count([
                ('ngay_bat_dau', '>=', week_start),
                ('ngay_bat_dau', '<=', week_end),
                ('trang_thai', '!=', 'huy')
            ])
            
            # Cuộc họp tháng này
            month_start = datetime.now().replace(day=1, hour=0, minute=0, second=0)
            record.cuoc_hop_thang_nay = self.env['dat_phong'].search_count([
                ('ngay_bat_dau', '>=', month_start),
                ('trang_thai', '!=', 'huy')
            ])
            
            # Sắp diễn ra (trong 24h tới)
            tomorrow = now + timedelta(days=1)
            record.sap_dien_ra = self.env['dat_phong'].search_count([
                ('ngay_bat_dau', '>', now),
                ('ngay_bat_dau', '<=', tomorrow),
                ('trang_thai', 'in', ['da_xac_nhan', 'tao_moi'])
            ])
            
            # Tỷ lệ sử dụng trung bình tháng này
            meetings = self.env['dat_phong'].search([
                ('ngay_bat_dau', '>=', month_start),
                ('trang_thai', 'in', ['da_xac_nhan', 'dang_dien_ra', 'hoan_thanh'])
            ])
            
            if meetings:
                total_hours = sum([
                    (m.ngay_ket_thuc - m.ngay_bat_dau).total_seconds() / 3600
                    for m in meetings
                ])
                # Giả sử mỗi phòng có thể dùng 8h/ngày, 30 ngày/tháng
                available_hours = record.tong_phong * 8 * 30
                record.ty_le_su_dung_trung_binh = (total_hours / available_hours * 100) if available_hours > 0 else 0
            else:
                record.ty_le_su_dung_trung_binh = 0
