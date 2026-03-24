#!/bin/bash
# 启动 xx的xxx 本地服务器

cd "$(dirname "$0")"
echo "正在启动服务器..."
echo "请用浏览器访问: http://localhost:8080"
echo "按 Ctrl+C 停止服务器"
python3 -m http.server 8080
