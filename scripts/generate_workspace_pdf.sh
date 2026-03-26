#!/bin/bash
# xx的xxx 化学工作空间 PDF 生成器

set -e

WORKSPACE_DIR="/root/.openclaw/workspace/xx的xxx"
OUTPUT_DIR="/root/.openclaw/workspace"
OUTPUT_PDF="$OUTPUT_DIR/xx的化学工作空间.pdf"
TEMP_DIR=$(mktemp -d)

cleanup() { rm -rf "$TEMP_DIR"; }
trap cleanup EXIT

echo "📄 正在生成化学工作空间 PDF..."

# 创建合并文档
MD_FILE="$TEMP_DIR/merged.md"

# Frontmatter - 不使用特殊 LaTeX 命令
printf '%s\n' '---' > "$MD_FILE"
printf '%s\n' 'title: "xx的化学工作空间"' >> "$MD_FILE"
printf '%s\n' 'author: "xx"' >> "$MD_FILE"
printf '%s\n' 'date: "2026年3月"' >> "$MD_FILE"
printf '%s\n' 'geometry: margin=2.5cm' >> "$MD_FILE"
printf '%s\n' 'fontsize: 11pt' >> "$MD_FILE"
printf '%s\n' 'papersize: a4' >> "$MD_FILE"
printf '%s\n' '---' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

# 第一部分：文献库
printf '%s\n' '# 第一部分：文献库' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

# 1.1 文献总索引
if [ -f "$WORKSPACE_DIR/xx的文献/文献总索引.md" ]; then
    printf '%s\n' '## 文献总索引' >> "$MD_FILE"
    cat "$WORKSPACE_DIR/xx的文献/文献总索引.md" >> "$MD_FILE"
    printf '\n\n---\n\n' >> "$MD_FILE"
fi

# 1.2 想法碎片
printf '%s\n' '## 想法碎片' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的文献/想法碎片.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

# 1.3 待读清单
printf '%s\n' '## 待读清单' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的文献/待读清单.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

# 1.4 按反应类型分类
printf '%s\n' '## 按反应类型分类' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的文献/按反应类型/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 1.5 按期刊分类
printf '%s\n' '## 按期刊分类' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的文献/按期刊/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 1.6 按年份分类
printf '%s\n' '## 按年份分类' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的文献/按年份/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 1.7 文献库详情
printf '%s\n' '## 文献库详情' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

find "$WORKSPACE_DIR/xx的文献/文献库" -name "*.md" -type f | sort | while read file; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        dir=$(basename $(dirname "$file"))
        printf '%s\n' "### $dir - $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 第二部分：ELN 电子实验记录本
printf '%s\n' '# 第二部分：ELN 电子实验记录本' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

# 2.1 ELN 总索引
printf '%s\n' '## ELN 总索引' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的ELN/ELN总索引.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

# 2.2 反应条件库
printf '%s\n' '## 反应条件库' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的ELN/反应条件库/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 2.3 化合物库
printf '%s\n' '## 化合物库' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

if [ -f "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/AZD7986_布瑞索卡替.md" ]; then
    printf '%s\n' '### AZD7986 布瑞索卡替' >> "$MD_FILE"
    cat "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/AZD7986_布瑞索卡替.md" >> "$MD_FILE"
    printf '\n\n---\n\n' >> "$MD_FILE"
fi

if [ -f "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-001_片段A.md" ]; then
    printf '%s\n' '#### 片段 A (INT-001)' >> "$MD_FILE"
    cat "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-001_片段A.md" >> "$MD_FILE"
    printf '\n\n---\n\n' >> "$MD_FILE"
fi

if [ -f "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-002_片段B.md" ]; then
    printf '%s\n' '#### 片段 B (INT-002)' >> "$MD_FILE"
    cat "$WORKSPACE_DIR/xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-002_片段B.md" >> "$MD_FILE"
    printf '\n\n---\n\n' >> "$MD_FILE"
fi

# 2.4 实验记录
printf '%s\n' '## 实验记录' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

printf '%s\n' '### 按时间索引' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的ELN/实验记录/按时间索引/按时间索引.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

printf '%s\n' '### 按化合物索引' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的ELN/实验记录/按化合物索引/按化合物索引.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

printf '%s\n' '### 化合物A总览' >> "$MD_FILE"
cat "$WORKSPACE_DIR/xx的ELN/实验记录/按化合物索引/化合物A总览.md" >> "$MD_FILE"
printf '\n\n---\n\n' >> "$MD_FILE"

find "$WORKSPACE_DIR/xx的ELN/实验记录" -name "实验记录.md" -type f | sort | while read file; do
    if [ -f "$file" ]; then
        dir=$(basename $(dirname "$file"))
        printf '%s\n' "### $dir" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 2.5 数据分析
printf '%s\n' '## 数据分析' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的ELN/数据分析/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 2.6 模板
printf '%s\n' '## 模板' >> "$MD_FILE"
printf '\n' >> "$MD_FILE"

for file in "$WORKSPACE_DIR/xx的ELN/模板/"*.md; do
    if [ -f "$file" ]; then
        name=$(basename "$file" .md)
        printf '%s\n' "### $name" >> "$MD_FILE"
        cat "$file" >> "$MD_FILE"
        printf '\n\n---\n\n' >> "$MD_FILE"
    fi
done

# 生成 PDF
echo "🔨 正在转换为 PDF..."

pandoc "$MD_FILE" \
    -o "$OUTPUT_PDF" \
    --pdf-engine=xelatex \
    -V CJKmainfont="Noto Sans CJK SC" \
    -V geometry:margin=2.5cm \
    --toc \
    --toc-depth=3 \
    --highlight-style=tango \
    --listings

echo "✅ PDF 生成完成: $OUTPUT_PDF"
ls -lh "$OUTPUT_PDF"
