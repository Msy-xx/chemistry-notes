@echo off
chcp 65001 > nul
echo 🚀 正在创建 workspace-html 目录结构...
echo.

set TARGET_DIR=C:\Users\14270\.openclaw\workspace-html
set WORKSPACE_DIR=C:\Users\14270\.openclaw\workspace

REM 创建目录
mkdir "%TARGET_DIR%" 2>nul
mkdir "%TARGET_DIR%\docs" 2>nul

echo 📁 目录已创建: %TARGET_DIR%
echo.

REM 复制 mkdocs.yml
echo 📝 下载配置文件...
echo 请手动复制我发的 mkdocs.yml 内容到:
echo %TARGET_DIR%\mkdocs.yml
echo.

echo ✅ 下一步:
echo 1. 复制 mkdocs.yml 到 %TARGET_DIR%
echo 2. 复制 start.bat 到 %TARGET_DIR%
echo 3. 复制 sync.bat 到 %TARGET_DIR%
echo 4. 运行 sync.bat 同步文件
echo 5. 运行 start.bat 启动服务器
echo.
pause