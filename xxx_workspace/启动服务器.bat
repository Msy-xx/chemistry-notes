@echo off
chcp 65001
cd /d "%~dp0"
echo 正在启动服务器...
echo 请用浏览器访问: http://localhost:8080
echo 按 Ctrl+C 停止服务器
python -m http.server 8080
pause
