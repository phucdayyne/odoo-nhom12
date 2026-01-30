#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script để validate cấu trúc 2 modules mới
"""

import os
import sys
from pathlib import Path

def check_module_structure(module_path):
    """Kiểm tra cấu trúc module"""
    results = {
        'module_name': module_path.name,
        'exists': module_path.exists(),
        'required_files': {},
        'required_dirs': {},
        'errors': [],
        'warnings': []
    }
    
    if not module_path.exists():
        results['errors'].append(f"Module không tồn tại: {module_path}")
        return results
    
    # Kiểm tra files bắt buộc
    required_files = {
        '__manifest__.py': '__manifest__.py',
        '__init__.py': '__init__.py',
        'README.md': 'README.md (optional)'
    }
    
    for file, desc in required_files.items():
        file_path = module_path / file
        exists = file_path.exists()
        results['required_files'][file] = exists
        if not exists and desc != 'README.md (optional)':
            results['errors'].append(f"Thiếu file: {file}")
    
    # Kiểm tra directories bắt buộc
    required_dirs = {
        'models': 'models/',
        'views': 'views/',
        'security': 'security/'
    }
    
    for dir_name, desc in required_dirs.items():
        dir_path = module_path / dir_name
        exists = dir_path.exists()
        results['required_dirs'][dir_name] = exists
        if not exists:
            results['warnings'].append(f"Thiếu thư mục: {desc}")
    
    # Kiểm tra models/__init__.py
    models_init = module_path / 'models' / '__init__.py'
    if not models_init.exists() and (module_path / 'models').exists():
        results['errors'].append("Thiếu models/__init__.py")
    
    # Kiểm tra ir.model.access.csv
    access_csv = module_path / 'security' / 'ir.model.access.csv'
    if not access_csv.exists() and (module_path / 'security').exists():
        results['warnings'].append("Thiếu security/ir.model.access.csv")
    
    # Kiểm tra __manifest__.py format
    manifest_path = module_path / '__manifest__.py'
    if manifest_path.exists():
        try:
            with open(manifest_path, 'r', encoding='utf-8') as f:
                content = f.read()
                if 'name' in content and 'version' in content:
                    results['manifest_valid'] = True
                else:
                    results['warnings'].append("__manifest__.py missing 'name' or 'version'")
        except Exception as e:
            results['errors'].append(f"Error reading __manifest__.py: {str(e)}")
    
    return results

def print_results(results):
    """In kết quả kiểm tra"""
    print(f"\n{'='*60}")
    print(f"Module: {results['module_name']}")
    print(f"{'='*60}")
    
    print(f"\n✓ Module tồn tại: {results['exists']}")
    
    print(f"\n📁 Files bắt buộc:")
    for file, exists in results['required_files'].items():
        status = "✅" if exists else "❌"
        print(f"  {status} {file}")
    
    print(f"\n📁 Directories bắt buộc:")
    for dir_name, exists in results['required_dirs'].items():
        status = "✅" if exists else "⚠️"
        print(f"  {status} {dir_name}/")
    
    if results['errors']:
        print(f"\n❌ Lỗi:")
        for error in results['errors']:
            print(f"  • {error}")
    
    if results['warnings']:
        print(f"\n⚠️  Cảnh báo:")
        for warning in results['warnings']:
            print(f"  • {warning}")
    
    if not results['errors']:
        print(f"\n✨ Module có cấu trúc hợp lệ!")
    
    return len(results['errors']) == 0

def main():
    """Main function"""
    project_root = Path(__file__).parent
    addons_path = project_root / 'addons'
    
    modules = [
        addons_path / 'quan_ly_tai_san',
        addons_path / 'mo_rong_phong_hop'
    ]
    
    print("\n" + "="*60)
    print("🔍 KIỂM TRA CẤU TRÚC MODULES")
    print("="*60)
    
    all_valid = True
    for module_path in modules:
        results = check_module_structure(module_path)
        valid = print_results(results)
        all_valid = all_valid and valid
    
    print("\n" + "="*60)
    if all_valid:
        print("✅ TẤT CẢ MODULES HỢP LỆ!")
        print("="*60)
        return 0
    else:
        print("❌ CÓ LỖI! VUI LÒNG SỬA CHỮA")
        print("="*60)
        return 1

if __name__ == '__main__':
    sys.exit(main())
