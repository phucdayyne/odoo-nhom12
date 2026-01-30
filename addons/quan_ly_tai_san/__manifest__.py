# -*- coding: utf-8 -*-
{
    'name': "Quản Lý Tài Sản",

    'summary': """
        Hệ thống quản lý tài sản của công ty: 
        cấp phát, bảo trì, theo dõi tài sản cho nhân viên.
    """,

    'description': """
        Module Quản Lý Tài Sản:
        - Quản lý danh sách tài sản (máy móc, thiết bị, nội thất...)
        - Phân loại tài sản theo loại/danh mục
        - Cấp phát tài sản cho nhân viên
        - Theo dõi lịch sử sử dụng tài sản
        - Quản lý bảo trì/bảo hành
        - Tích hợp với module Nhân Sự để quản lý tài sản của từng nhân viên
    """,

    'author': "FIT-DNU Team",
    'website': "https://github.com/FIT-DNU/Business-Internship",
    'category': 'Human Resources',
    'version': '15.0.1.0.0',

    # Module dependencies
    'depends': ['base', 'nhan_su', 'mail'],

    # Data files
    'data': [
        'security/ir.model.access.csv',
        'views/loai_tai_san_views.xml',
        'views/tai_san_views.xml',
        'views/phan_bo_tai_san_views.xml',
        'views/lich_su_tai_san_views.xml',
        'views/menu.xml',
        'data/loai_tai_san_data.xml',
        'data/demo.xml',
    ],

    'demo': [
        'data/demo.xml',
    ],

    'assets': {
        'web.assets_backend': [
            'quan_ly_tai_san/static/src/css/pro_ui.css',
        ],
    },

    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
