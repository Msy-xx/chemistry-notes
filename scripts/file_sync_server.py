#!/usr/bin/env python3
"""
文件同步服务 - 监控PDF变化并推送到Windows
"""

import os
import time
import http.server
import socketserver
import threading
from pathlib import Path
from datetime import datetime
import hashlib

# 配置
WATCH_FILE = Path("/root/.openclaw/workspace/xx的化学工作空间.pdf")
PORT = 8765

def get_file_hash(filepath):
    """获取文件哈希"""
    if not filepath.exists():
        return None
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

class SyncHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP 请求处理"""
    
    def log_message(self, format, *args):
        # 简化日志
        pass
    
    def do_GET(self):
        """处理 GET 请求"""
        if self.path == '/status':
            # 返回文件状态
            if WATCH_FILE.exists():
                stat = WATCH_FILE.stat()
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                import json
                data = {
                    'exists': True,
                    'size': stat.st_size,
                    'mtime': stat.st_mtime,
                    'hash': get_file_hash(WATCH_FILE)
                }
                self.wfile.write(json.dumps(data).encode())
            else:
                self.send_response(404)
                self.end_headers()
                self.wfile.write(b'{"exists": false}')
        
        elif self.path == '/download':
            # 下载文件
            if WATCH_FILE.exists():
                self.send_response(200)
                self.send_header('Content-type', 'application/pdf')
                self.send_header('Content-Disposition', f'attachment; filename="{WATCH_FILE.name}"')
                self.send_header('Content-Length', str(WATCH_FILE.stat().st_size))
                self.end_headers()
                with open(WATCH_FILE, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_response(404)
                self.end_headers()
        
        else:
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>xx的化学工作空间 - 文件同步</title>
    <meta charset="utf-8">
    <style>
        body {{ font-family: sans-serif; max-width: 800px; margin: 50px auto; padding: 20px; }}
        .status {{ padding: 20px; border-radius: 8px; margin: 20px 0; }}
        .ok {{ background: #d4edda; color: #155724; }}
        .info {{ background: #e2e3e5; color: #383d41; }}
        .btn {{ display: inline-block; padding: 10px 20px; background: #007bff; color: white; text-decoration: none; border-radius: 4px; margin: 10px 0; }}
    </style>
</head>
<body>
    <h1>📄 xx的化学工作空间</h1>
    <div class="status ok">
        <strong>PDF 文件状态：</strong> {'已生成' if WATCH_FILE.exists() else '未找到'}
    </div>
    <div class="status info">
        <p><strong>文件路径：</strong> {WATCH_FILE}</p>
        <p><strong>文件大小：</strong> {WATCH_FILE.stat().st_size / 1024 / 1024:.2f} MB</p>
        <p><strong>最后修改：</strong> {datetime.fromtimestamp(WATCH_FILE.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S') if WATCH_FILE.exists() else 'N/A'}</p>
    </div>
    <p>
        <a href="/download" class="btn">📥 下载 PDF</a>
    </p>
    <hr>
    <p><small>Windows 自动同步脚本会从这里拉取文件</small></p>
</body>
</html>
"""
            self.wfile.write(html.encode('utf-8'))

def start_server():
    """启动 HTTP 服务"""
    with socketserver.TCPServer(("0.0.0.0", PORT), SyncHandler) as httpd:
        print(f"🌐 文件同步服务已启动: http://0.0.0.0:{PORT}")
        httpd.serve_forever()

def monitor_and_update():
    """监控文件变化并记录"""
    last_hash = None
    print("👁️ 开始监控 PDF 文件变化...")
    
    while True:
        if WATCH_FILE.exists():
            current_hash = get_file_hash(WATCH_FILE)
            if current_hash != last_hash:
                last_hash = current_hash
                print(f"✅ PDF 已更新: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"   文件大小: {WATCH_FILE.stat().st_size / 1024:.1f} KB")
        time.sleep(5)

if __name__ == "__main__":
    # 启动 HTTP 服务（后台线程）
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()
    
    # 主线程监控文件
    monitor_and_update()
