#!/bin/bash
# PDF 更新检测并发送脚本
# 由 cron 定时调用

PDF_FILE="/root/.openclaw/workspace/xx的化学工作空间.pdf"
TRIGGER_FILE="/tmp/pdf_update_trigger"
LOCK_FILE="/tmp/pdf_send.lock"

# 检查触发文件
if [ ! -f "$TRIGGER_FILE" ]; then
    exit 0
fi

# 防止并发
if [ -f "$LOCK_FILE" ]; then
    PID=$(cat "$LOCK_FILE" 2>/dev/null)
    if kill -0 "$PID" 2>/dev/null; then
        exit 0
    fi
fi
echo $$ > "$LOCK_FILE"

# 读取触发信息
TRIGGER_TIME=$(cat "$TRIGGER_FILE")
echo "检测到 PDF 更新触发 (时间: $TRIGGER_TIME)"

# 检查 PDF 是否存在
if [ ! -f "$PDF_FILE" ]; then
    echo "错误: PDF 文件不存在"
    rm -f "$TRIGGER_FILE" "$LOCK_FILE"
    exit 1
fi

# 获取文件信息
FILE_SIZE=$(du -h "$PDF_FILE" | cut -f1)
FILE_HASH=$(md5sum "$PDF_FILE" | cut -d' ' -f1 | cut -c1-8)

echo "准备发送 PDF:"
echo "  文件: $PDF_FILE"
echo "  大小: $FILE_SIZE"
echo "  哈希: $FILE_HASH"

# 删除触发文件（标记已处理）
rm -f "$TRIGGER_FILE"

# 发送通知到主会话
# 使用 touch 创建一个标记，由主会话检测
MARKER_FILE="/tmp/pdf_ready_to_send"
echo "PDF更新|$PDF_FILE|$FILE_SIZE|$FILE_HASH" > "$MARKER_FILE"

echo "已创建发送标记: $MARKER_FILE"

rm -f "$LOCK_FILE"
exit 0
