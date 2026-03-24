#!/bin/bash
# MkDocs 一键启动脚本

cd /root/.openclaw/workspace-html

echo "🔄 同步文件..."
./sync.sh

echo ""
echo "🚀 启动 MkDocs 服务器..."
echo "📖 访问: http://localhost:8080"
echo "⏹️  按 Ctrl+C 停止"
echo ""

mkdocs serve --dev-addr=0.0.0.0:8080