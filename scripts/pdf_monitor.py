#!/usr/bin/env python3
"""
PDF 变更监控 + 自动推送服务
当 xx的化学工作空间.pdf 变化时，通过消息通道发送通知
"""

import os
import sys
import time
import hashlib
from pathlib import Path
from datetime import datetime

# 配置
PDF_FILE = Path("/root/.openclaw/workspace/xx的化学工作空间.pdf")
STATE_FILE = Path("/tmp/pdf_sync_state.json")
CHECK_INTERVAL = 30  # 每30秒检查一次

def log(msg):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] {msg}")
    sys.stdout.flush()

def get_file_hash(filepath):
    """计算文件 MD5"""
    if not filepath.exists():
        return None
    with open(filepath, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

def get_file_info():
    """获取文件信息"""
    if not PDF_FILE.exists():
        return None
    stat = PDF_FILE.stat()
    return {
        'hash': get_file_hash(PDF_FILE),
        'size': stat.st_size,
        'mtime': stat.st_mtime
    }

def load_state():
    """加载上次状态"""
    import json
    if STATE_FILE.exists():
        try:
            with open(STATE_FILE, 'r') as f:
                return json.load(f)
        except:
            pass
    return None

def save_state(state):
    """保存当前状态"""
    import json
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f)

def notify_update(file_info):
    """
    文件更新通知
    写入标记文件，由外部服务读取并发送
    """
    import json
    
    notify_file = Path("/tmp/pdf_update_notify.json")
    notification = {
        'timestamp': datetime.now().isoformat(),
        'file_path': str(PDF_FILE),
        'file_size': file_info['size'],
        'file_hash': file_info['hash'],
        'status': 'updated'
    }
    
    with open(notify_file, 'w') as f:
        json.dump(notification, f, indent=2)
    
    log(f"✅ 标记更新通知: {PDF_FILE.name} ({file_info['size'] // 1024} KB)")
    
    # 同时写入一个触发文件，便于外部脚本检测
    trigger_file = Path("/tmp/pdf_update_trigger")
    trigger_file.write_text(datetime.now().isoformat())

def main():
    log("👁️ PDF 监控服务启动")
    log(f"   监控文件: {PDF_FILE}")
    log(f"   检查间隔: {CHECK_INTERVAL}秒")
    
    # 加载上次状态
    last_state = load_state()
    
    if last_state:
        log(f"   上次状态: {last_state.get('hash', 'N/A')[:8]}... ({last_state.get('size', 0) // 1024} KB)")
    else:
        log("   首次运行，将当前文件作为基准")
        current = get_file_info()
        if current:
            save_state(current)
            last_state = current
    
    while True:
        time.sleep(CHECK_INTERVAL)
        
        current = get_file_info()
        if not current:
            log("⚠️ PDF 文件不存在")
            continue
        
        # 检测变化
        if last_state is None or current['hash'] != last_state.get('hash'):
            if last_state:
                log(f"📤 检测到文件变化!")
                log(f"   旧: {last_state.get('hash', 'N/A')[:8]}... ({last_state.get('size', 0) // 1024} KB)")
                log(f"   新: {current['hash'][:8]}... ({current['size'] // 1024} KB)")
                
                # 触发通知
                notify_update(current)
            else:
                log(f"📄 首次检测到文件: {current['hash'][:8]}... ({current['size'] // 1024} KB)")
            
            # 更新状态
            save_state(current)
            last_state = current
        else:
            log(f"⏳ 文件未变化 ({current['size'] // 1024} KB)")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log("👋 监控服务已停止")
        sys.exit(0)
