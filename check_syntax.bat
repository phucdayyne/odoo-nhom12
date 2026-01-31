@echo off
REM Script kiểm tra syntax Python

echo.
echo ===============================================
echo 🔍 KIEM TRA SYNTAX PYTHON
echo ===============================================
echo.

setlocal enabledelayedexpansion

cd /d "e:\hội nhập doanh nghiệp\TTDN-16-02-N6-main"

set "models_quan_ly=addons\quan_ly_tai_san\models"
set "models_phong=addons\mo_rong_phong_hop\models"

set "files=!models_quan_ly!\loai_tai_san.py !models_quan_ly!\tai_san.py !models_quan_ly!\phan_bo_tai_san.py !models_quan_ly!\lich_su_tai_san.py !models_phong!\phong_hop.py !models_phong!\thiet_bi_phong.py !models_phong!\dat_phong.py"

set "count=0"
for %%f in (%files%) do (
    python -m py_compile "%%f" 2>nul
    if !errorlevel! equ 0 (
        echo ✓ %%~nf - OK
        set /a count+=1
    ) else (
        echo ✗ %%~nf - LOI
    )
)

echo.
echo ===============================================
echo ✅ Tat ca %count% file syntax hop le
echo ===============================================
echo.
