#!/bin/bash
# Workspace to MkDocs 同步脚本
# 监控 workspace 变化并自动同步到 mkdocs

WORKSPACE_DIR="/root/.openclaw/workspace"
MKDOCS_DIR="/root/.openclaw/workspace-html/docs"

echo "🔄 同步 workspace 到 MkDocs..."

# 创建必要的目录结构
mkdir -p "$MKDOCS_DIR"

# 复制所有 Markdown 文件，保持目录结构
find "$WORKSPACE_DIR" -type f \( -name "*.md" -o -name "*.txt" \) | while read file; do
    # 计算相对路径
    rel_path="${file#$WORKSPACE_DIR/}"
    target_dir="$MKDOCS_DIR/$(dirname "$rel_path")"
    target_file="$MKDOCS_DIR/$rel_path"
    
    # 创建目标目录
    mkdir -p "$target_dir"
    
    # 复制文件
    cp "$file" "$target_file"
    echo "  ✓ $rel_path"
done

# 复制其他资源文件（图片等）
find "$WORKSPACE_DIR" -type f \( -name "*.png" -o -name "*.jpg" -o -name "*.jpeg" -o -name "*.gif" -o -name "*.svg" -o -name "*.pdf" \) | while read file; do
    rel_path="${file#$WORKSPACE_DIR/}"
    target_dir="$MKDOCS_DIR/$(dirname "$rel_path")"
    target_file="$MKDOCS_DIR/$rel_path"
    
    mkdir -p "$target_dir"
    cp "$file" "$target_file"
    echo "  📎 $rel_path"
done

echo "✅ 同步完成！"
echo "📁 文件数量: $(find "$MKDOCS_DIR" -type f | wc -l)"