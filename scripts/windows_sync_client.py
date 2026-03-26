#!/usr/bin/env python3
"""
Windows PDF 同步客户端 - 自动从服务器拉取最新PDF
"""

import os
import sys
import json
import time
import hashlib
import urllib.request
from pathlib import Path
from datetime import datetime

# ========== 配置 ==========
# 服务器地址（改成你的服务器IP）
SERVER_HOST = "YOUR_SERVER_IP"  # <-- 修改为你的服务器IP，比如 "192.168.1.100"
SERVER_PORT = 8765

# 本地保存路径（改成你想要的路径）
LOCAL_PATH = Path(r"D:\化学工作空间")
# ==========================

SERVER_URL = f"http://{SERVER_HOST}:{SERVER_PORT}"
PDF_NAME = "xx的化学工作空间.pdf"

def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

def get_local_hash(filepath):
    if not filepath.exists():
        return None
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def check_update():
    """检查是否有更新"""
    try:
        # 获取服务器状态
        with urllib.request.urlopen(f"{SERVER_URL}/status", timeout=10) as resp:
            server_info = json.loads(resp.read().decode())
        
        if not server_info.get('exists'):
            log("❌ 服务器上没有 PDF 文件")
            return False
        
        local_file = LOCAL_PATH / PDF_NAME
        local_hash = get_local_hash(local_file)
        server_hash = server_info.get('hash')
        
        if local_hash == server_hash:
            return False  # 没有变化
        
        log(f"📥 发现新版本 (服务器: {server_info.get('size', 0) // 1024} KB)")
        return True
        
    except Exception as e:
        log(f"⚠️ 检查更新失败: {e}")
        return False

def download_pdf():
    """下载 PDF"""
    try:
        LOCAL_PATH.mkdir(parents=True, exist_ok=True)
        local_file = LOCAL_PATH / PDF_NAME
        
        log(f"📥 正在下载到: {local_file}")
        
        with urllib.request.urlopen(f"{SERVER_URL}/download", timeout=60) as resp:
            with open(local_file, 'wb') as f:
                f.write(resp.read())
        
        file_size = local_file.stat().st_size
        log(f"✅ 下载完成! ({file_size // 1024} KB)")
        return True
        
    except Exception as e:
        log(f"❌ 下载失败: {e}")
        return False

def main():
    log("🚀 Windows PDF 同步客户端启动")
    log(f"   服务器: {SERVER_URL}")
    log(f"   保存路径: {LOCAL_PATH}")
    
    # 首次运行先下载一次
    if check_update():
        download_pdf()
    else:
        log("⏳ 本地已是最新版本")
    
    # 持续监控
    while True:
        time.sleep(30)  # 每30秒检查一次
        if check_update():
            download_pdf()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("👋 已停止同步")
        sys.exit(0)
