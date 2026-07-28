@echo off
chcp 65001 >nul

echo ===========================================
echo 化学实验记录本 - 局域网版
echo ===========================================
echo.

REM 获取本地IP地址
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| findstr /i "IPv4"') do (
    set ip=%%a
    goto :found_ip
)
:found_ip
set ip=%ip: =%
echo 本地IP地址: %ip%
echo.
echo 本机访问:    http://localhost:5001
echo 局域网访问:  http://%ip%:5001
echo 手机/平板访问: http://%ip%:5001
echo.
echo 请确保手机和电脑连接同一个WiFi
echo ===========================================
echo.

python app.py

pause
