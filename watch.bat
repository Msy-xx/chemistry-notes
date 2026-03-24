@echo off
chcp 65001 > nul
echo 🔄 自动监控同步工具
echo =========================
echo.
echo 此脚本会：
echo  1. 监控 workspace 文件变化
echo  2. 自动同步到 MkDocs
echo  3. MkDocs 自动刷新浏览器
echo.
echo ⏹️ 按 Ctrl+C 停止监控
echo.

cd /d "C:\Users\14270\.openclaw\workspace-html"

REM 安装依赖（首次运行）
if not exist node_modules (
    echo 📦 安装监控依赖...
    call npm init -y
    call npm install chokidar-cli
)

REM 启动 MkDocs（后台）
echo 🚀 启动 MkDocs 服务器...
start "MkDocs Server" cmd /c "mkdocs serve --dev-addr=127.0.0.1:8080"

REM 等待 MkDocs 启动
timeout /t 3 /nobreak > nul

REM 使用 chokidar 监控文件变化
echo 👁️ 开始监控 workspace 变化...
npx chokidar "C:\Users\14270\.openclaw\workspace\**\*" -c "call sync.bat && echo [自动同步] %time%"

REM 清理
taskkill /FI "WINDOWTITLE eq MkDocs Server" /F > nul 2>&1
echo.
echo ⏹️ 监控已停止