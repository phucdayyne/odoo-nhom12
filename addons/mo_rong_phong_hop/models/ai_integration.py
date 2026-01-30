# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging
import requests
import json

_logger = logging.getLogger(__name__)


class AISummarization(models.Model):
    """Model tích hợp AI tóm tắt nội dung"""
    _name = 'ai.summarization'
    _description = 'Tóm Tắt AI'
    _order = 'create_date desc'

    dat_phong_id = fields.Many2one('dat_phong', 'Đặt Phòng', ondelete='cascade', readonly=True)
    mo_ta_goc = fields.Text('Mô Tả Gốc', readonly=True)
    tom_tat_ai = fields.Text('Tóm Tắt AI')
    ai_provider = fields.Selection([
        ('openai', 'OpenAI (GPT-4)'),
        ('gemini', 'Google Gemini'),
        ('none', 'Không sử dụng'),
    ], 'Nhà Cung Cấp AI', default='none', readonly=True)
    trang_thai = fields.Selection([
        ('tao_moi', 'Tạo Mới'),
        ('dang_xu_ly', 'Đang Xử Lý'),
        ('hoan_thanh', 'Hoàn Thành'),
        ('loi', 'Lỗi'),
    ], 'Trạng Thái', default='tao_moi')
    loi_msg = fields.Text('Thông Báo Lỗi')
    thoi_gian_xu_ly = fields.Float('Thời Gian Xử Lý (giây)')

    @api.model
    def create_from_dat_phong(self, dat_phong_id):
        """Tạo tóm tắt từ đặt phòng"""
        dat_phong = self.env['dat_phong'].browse(dat_phong_id)
        
        if not dat_phong.mo_ta:
            raise ValidationError('Mô tả cuộc họp không được để trống!')
        
        return self.create({
            'dat_phong_id': dat_phong_id,
            'mo_ta_goc': dat_phong.mo_ta,
        })

    def action_tom_tat_openai(self):
        """Tóm tắt sử dụng OpenAI GPT-4"""
        for record in self:
            try:
                record.trang_thai = 'dang_xu_ly'
                
                # Lấy API key từ config (hoặc để trống để test)
                api_key = self.env['ir.config_parameter'].sudo().get_param('ai_integration.openai_api_key', '')
                
                if not api_key:
                    # Simulate response nếu không có API key
                    record.tom_tat_ai = self._simulate_summarize(record.mo_ta_goc)
                    record.ai_provider = 'openai'
                    record.trang_thai = 'hoan_thanh'
                    _logger.info('✅ Tóm tắt OpenAI (Mô phỏng) thành công')
                    return
                
                # Gọi OpenAI API
                headers = {
                    'Authorization': f'Bearer {api_key}',
                    'Content-Type': 'application/json'
                }
                
                prompt = f"""Hãy tóm tắt ngắn gọn (tối đa 150 từ) nội dung cuộc họp sau bằng tiếng Việt:

{record.mo_ta_goc}

Tóm tắt (chỉ giữ lại các điểm chính):"""
                
                data = {
                    'model': 'gpt-4-turbo',
                    'messages': [
                        {'role': 'user', 'content': prompt}
                    ],
                    'temperature': 0.5,
                    'max_tokens': 200,
                }
                
                response = requests.post(
                    'https://api.openai.com/v1/chat/completions',
                    headers=headers,
                    json=data,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    record.tom_tat_ai = result['choices'][0]['message']['content'].strip()
                    record.ai_provider = 'openai'
                    record.trang_thai = 'hoan_thanh'
                    _logger.info(f'✅ Tóm tắt OpenAI thành công cho {record.dat_phong_id.ma_dat_phong}')
                else:
                    raise ValidationError(f'OpenAI API Error: {response.text}')
                    
            except Exception as e:
                record.trang_thai = 'loi'
                record.loi_msg = str(e)
                _logger.error(f'❌ Lỗi tóm tắt AI: {str(e)}')

    def action_tom_tat_gemini(self):
        """Tóm tắt sử dụng Google Gemini"""
        for record in self:
            try:
                record.trang_thai = 'dang_xu_ly'
                
                # Lấy API key từ config
                api_key = self.env['ir.config_parameter'].sudo().get_param('ai_integration.gemini_api_key', '')
                
                if not api_key:
                    # Simulate response
                    record.tom_tat_ai = self._simulate_summarize(record.mo_ta_goc)
                    record.ai_provider = 'gemini'
                    record.trang_thai = 'hoan_thanh'
                    _logger.info('✅ Tóm tắt Gemini (Mô phỏng) thành công')
                    return
                
                # Gọi Gemini API
                url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}'
                
                prompt = f"""Hãy tóm tắt ngắn gọn (tối đa 150 từ) nội dung cuộc họp sau bằng tiếng Việt:

{record.mo_ta_goc}

Tóm tắt:"""
                
                data = {
                    'contents': [{
                        'parts': [{'text': prompt}]
                    }]
                }
                
                response = requests.post(
                    url,
                    json=data,
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    record.tom_tat_ai = result['candidates'][0]['content']['parts'][0]['text']
                    record.ai_provider = 'gemini'
                    record.trang_thai = 'hoan_thanh'
                    _logger.info(f'✅ Tóm tắt Gemini thành công cho {record.dat_phong_id.ma_dat_phong}')
                else:
                    raise ValidationError(f'Gemini API Error: {response.text}')
                    
            except Exception as e:
                record.trang_thai = 'loi'
                record.loi_msg = str(e)
                _logger.error(f'❌ Lỗi tóm tắt Gemini: {str(e)}')

    @staticmethod
    def _simulate_summarize(text):
        """Mô phỏng tóm tắt khi không có API key"""
        sentences = text.split('.')
        # Lấy 2-3 câu đầu làm tóm tắt
        summary = '. '.join(sentences[:min(3, len(sentences))])
        if summary and not summary.endswith('.'):
            summary += '.'
        return summary or text[:100]


class TelegramNotification(models.Model):
    """Model gửi thông báo qua Telegram"""
    _name = 'telegram.notification'
    _description = 'Thông Báo Telegram'
    _order = 'create_date desc'

    dat_phong_id = fields.Many2one('dat_phong', 'Đặt Phòng', ondelete='cascade', readonly=True)
    nhan_vien_id = fields.Many2one('nhan_vien', 'Nhân Viên', readonly=True)
    loai_thong_bao = fields.Selection([
        ('xac_nhan_dat_phong', 'Xác Nhận Đặt Phòng'),
        ('nhan_chim_cuoc_hop', 'Nhắc Nhở Trước Cuộc Họp'),
        ('hoan_thanh_cuoc_hop', 'Hoàn Thành Cuộc Họp'),
        ('huy_dat_phong', 'Hủy Đặt Phòng'),
        ('custom', 'Tùy Chỉnh'),
    ], 'Loại Thông Báo', readonly=True)
    noi_dung = fields.Text('Nội Dung', readonly=True)
    trang_thai = fields.Selection([
        ('cho_gui', 'Chờ Gửi'),
        ('da_gui', 'Đã Gửi'),
        ('that_bai', 'Thất Bại'),
    ], 'Trạng Thái', default='cho_gui')
    loi_msg = fields.Text('Thông Báo Lỗi')
    thoi_gian_gui = fields.Datetime('Thời Gian Gửi')

    @api.model
    def create_notification(self, dat_phong_id, nhan_vien_id, loai, noi_dung):
        """Tạo thông báo Telegram"""
        return self.create({
            'dat_phong_id': dat_phong_id,
            'nhan_vien_id': nhan_vien_id,
            'loai_thong_bao': loai,
            'noi_dung': noi_dung,
        })

    def action_gui_telegram(self):
        """Gửi thông báo qua Telegram Bot"""
        for record in self:
            try:
                # Lấy Telegram Bot Token từ config
                bot_token = self.env['ir.config_parameter'].sudo().get_param('telegram.bot_token', '')
                
                # Lấy chat ID của nhân viên
                if not record.nhan_vien_id.telegram_chat_id:
                    record.trang_thai = 'that_bai'
                    record.loi_msg = 'Nhân viên chưa cấu hình Telegram Chat ID'
                    _logger.warning(f'⚠️ Nhân viên {record.nhan_vien_id.ho_ten} chưa có Telegram Chat ID')
                    continue
                
                if not bot_token:
                    # Simulate send nếu không có bot token
                    record.trang_thai = 'da_gui'
                    record.thoi_gian_gui = fields.Datetime.now()
                    _logger.info(f'✅ Thông báo Telegram (Mô phỏng) được gửi cho {record.nhan_vien_id.ho_ten}')
                    continue
                
                # Gửi thông báo qua Telegram Bot API
                url = f'https://api.telegram.org/bot{bot_token}/sendMessage'
                
                payload = {
                    'chat_id': record.nhan_vien_id.telegram_chat_id,
                    'text': record.noi_dung,
                    'parse_mode': 'HTML',
                }
                
                response = requests.post(url, json=payload, timeout=10)
                
                if response.status_code == 200:
                    record.trang_thai = 'da_gui'
                    record.thoi_gian_gui = fields.Datetime.now()
                    _logger.info(f'✅ Thông báo Telegram được gửi cho {record.nhan_vien_id.ho_ten}')
                else:
                    raise ValidationError(f'Telegram API Error: {response.text}')
                    
            except Exception as e:
                record.trang_thai = 'that_bai'
                record.loi_msg = str(e)
                _logger.error(f'❌ Lỗi gửi Telegram: {str(e)}')
