# -*- coding: utf-8 -*-
from odoo import models, fields

class BookingService(models.Model):
    _name = 'booking.service'
    _description = 'Dịch Vụ Đi Kèm (Teabreak/Trang Thiết Bị)'
    _rec_name = 'name'

    name = fields.Char('Tên Dịch Vụ', required=True)
    description = fields.Text('Mô Tả')
    price = fields.Float('Chi Phí (Dự Kiến)', default=0.0)
    is_active = fields.Boolean('Đang Cung Cấp', default=True)
