# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class CalendarEvent(models.Model):
    _inherit = 'calendar.event'

    phong_hop_id = fields.Many2one('tai_san', string='Phòng Họp', domain="[('is_phong_hop', '=', True)]")
    nguoi_dat_id = fields.Many2one('hr.employee', string='Người Đặt Phòng')
    so_nguoi_du_hop = fields.Integer(string='Số Người Dự Họp', default=1)
    service_ids = fields.Many2many('booking.service', string='Dịch Vụ Đi Kèm')

    @api.constrains('so_nguoi_du_hop', 'phong_hop_id')
    def _check_suc_chua(self):
        for record in self:
            if record.phong_hop_id and record.phong_hop_id.suc_chua > 0:
                if record.so_nguoi_du_hop > record.phong_hop_id.suc_chua:
                    raise ValidationError(f"Số người dự họp ({record.so_nguoi_du_hop}) vượt quá sức chứa của phòng {record.phong_hop_id.ten_tai_san} ({record.phong_hop_id.suc_chua} người).")

    @api.constrains('start', 'stop', 'phong_hop_id')
    def _check_overlap(self):
        for record in self:
            if record.phong_hop_id:
                domain = [
                    ('id', '!=', record.id),
                    ('phong_hop_id', '=', record.phong_hop_id.id),
                    ('start', '<', record.stop),
                    ('stop', '>', record.start),
                ]
                conflicts = self.search_count(domain)
                if conflicts > 0:
                    raise ValidationError(f"Phòng {record.phong_hop_id.ten_tai_san} đã bị trùng lịch trong khoảng thời gian này!")
