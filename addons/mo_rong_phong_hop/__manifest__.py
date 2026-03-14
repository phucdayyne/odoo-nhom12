# -*- coding: utf-8 -*-
{
    'name': "Quản Lý Phòng Họp",

    'summary': """
        Hệ thống quản lý phòng họp: 
        quản lý phòng, thiết bị, đặt phòng, thông báo.
    """,

    'description': """
        Module Mở Rộng Phòng Họp:
        - Quản lý danh sách phòng họp
        - Quản lý thiết bị trong phòng
        - Đặt phòng họp (tích hợp với Calendar)
        - Theo dõi tình trạng phòng
        - Gửi thông báo khi có cuộc họp
        - Tích hợp với module Tài Sản để quản lý thiết bị
        - Tích hợp với module Nhân Sự để quản lý người tham dự
        - Dashboard & Reports: Thống kê sử dụng phòng, báo cáo chi tiết
        - Automation: Tự động tạo Calendar Event và gửi Email thông báo
    """,

    'author': "FIT-DNU Team",
    'website': "https://github.com/FIT-DNU/Business-Internship",
    'category': 'Human Resources',
    'version': '15.0.1.0.0',

    # Module dependencies
    'depends': ['base', 'calendar', 'hr', 'quan_ly_tai_san', 'mail'],

    # Data files
    'data': [
        'security/ir.model.access.csv',
        'data/email_template_dat_phong.xml',  # Email template (simplified version)
        'views/menu_root.xml',  # Root menu FIRST
        'views/calendar_event_inherit_views.xml',
        'views/thiet_bi_phong_views.xml',
        'views/dashboard_views.xml',  # Dashboard & Reports
        'views/ai_integration_views.xml',  # AI & Telegram Integration
        'views/menu.xml',  # Submenus LAST
    ],
    
    # Assets for web (CSS/JS)
    'assets': {
        'web.assets_backend': [
            'mo_rong_phong_hop/static/src/css/dashboard.css',
            'mo_rong_phong_hop/static/src/css/pro_ui.css',
        ],
    },

    'demo': [
        'data/demo.xml',
    ],

    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
