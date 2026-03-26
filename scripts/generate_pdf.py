#!/usr/bin/env python3
"""
xx的xxx 化学工作空间 PDF 生成器
使用 markdown-pdf 库
"""

import os
import sys
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

# 配置
WORKSPACE_DIR = Path("/root/.openclaw/workspace/xx的xxx")
OUTPUT_DIR = Path("/root/.openclaw/workspace")
OUTPUT_PDF = OUTPUT_DIR / "xx的化学工作空间.pdf"

def collect_markdown_files():
    """收集所有 Markdown 文件并按逻辑顺序组织"""
    files = []
    
    # 第一部分：文献库
    files.append(("文献总索引", WORKSPACE_DIR / "xx的文献/文献总索引.md"))
    files.append(("想法碎片", WORKSPACE_DIR / "xx的文献/想法碎片.md"))
    files.append(("待读清单", WORKSPACE_DIR / "xx的文献/待读清单.md"))
    
    # 按反应类型
    reaction_types = sorted((WORKSPACE_DIR / "xx的文献/按反应类型").glob("*.md"))
    for f in reaction_types:
        files.append((f"反应类型: {f.stem}", f))
    
    # 按期刊
    journals = sorted((WORKSPACE_DIR / "xx的文献/按期刊").glob("*.md"))
    for f in journals:
        files.append((f"期刊: {f.stem}", f))
    
    # 按年份
    years = sorted((WORKSPACE_DIR / "xx的文献/按年份").glob("*.md"))
    for f in years:
        files.append((f"年份: {f.stem}", f))
    
    # 文献库详情
    lib_files = sorted((WORKSPACE_DIR / "xx的文献/文献库").rglob("*.md"))
    for f in lib_files:
        category = f.parent.name
        files.append((f"文献库: {category}/{f.stem}", f))
    
    # 第二部分：ELN
    files.append(("ELN总索引", WORKSPACE_DIR / "xx的ELN/ELN总索引.md"))
    
    # 反应条件库
    reaction_conditions = sorted((WORKSPACE_DIR / "xx的ELN/反应条件库").glob("*.md"))
    for f in reaction_conditions:
        files.append((f"反应条件: {f.stem}", f))
    
    # 化合物库
    azd7986 = WORKSPACE_DIR / "xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替"
    if (azd7986 / "AZD7986_布瑞索卡替.md").exists():
        files.append(("化合物: AZD7986", azd7986 / "AZD7986_布瑞索卡替.md"))
    if (azd7986 / "INT-001_片段A.md").exists():
        files.append(("化合物: 片段A", azd7986 / "INT-001_片段A.md"))
    if (azd7986 / "INT-002_片段B.md").exists():
        files.append(("化合物: 片段B", azd7986 / "INT-002_片段B.md"))
    
    # 实验记录
    files.append(("实验记录: 按时间索引", WORKSPACE_DIR / "xx的ELN/实验记录/按时间索引/按时间索引.md"))
    files.append(("实验记录: 按化合物索引", WORKSPACE_DIR / "xx的ELN/实验记录/按化合物索引/按化合物索引.md"))
    files.append(("实验记录: 化合物A总览", WORKSPACE_DIR / "xx的ELN/实验记录/按化合物索引/化合物A总览.md"))
    
    exp_records = sorted((WORKSPACE_DIR / "xx的ELN/实验记录").rglob("实验记录.md"))
    for f in exp_records:
        exp_name = f.parent.name
        files.append((f"实验: {exp_name}", f))
    
    # 数据分析
    data_analysis = sorted((WORKSPACE_DIR / "xx的ELN/数据分析").glob("*.md"))
    for f in data_analysis:
        files.append((f"数据分析: {f.stem}", f))
    
    # 模板
    templates = sorted((WORKSPACE_DIR / "xx的ELN/模板").glob("*.md"))
    for f in templates:
        files.append((f"模板: {f.stem}", f))
    
    return files

def generate_pdf():
    """生成 PDF"""
    print("📄 正在生成化学工作空间 PDF...")
    
    # 创建 PDF - 不使用目录
    pdf = MarkdownPdf(toc_level=0)
    
    # 封面
    cover = """# xx的化学工作空间

**生成日期:** 2026年3月25日

---

## 目录概览

### 第一部分：文献库
- 文献总索引
- 想法碎片
- 待读清单
- 按反应类型分类
- 按期刊分类
- 按年份分类
- 文献库详情

### 第二部分：ELN 电子实验记录本
- ELN总索引
- 反应条件库
- 化合物库
- 实验记录
- 数据分析
- 模板

---

"""
    pdf.add_section(Section(cover))
    
    # 第一部分标题
    pdf.add_section(Section("# 第一部分：文献库\n\n"))
    
    # 收集文件
    files = collect_markdown_files()
    
    # 添加每个部分
    current_part = "第一部分：文献库"
    for title, filepath in files:
        if not filepath.exists():
            print(f"  ⚠️ 跳过缺失文件: {filepath}")
            continue
        
        # 检测部分变化
        part = "第一部分：文献库" if "文献" in str(filepath) else "第二部分：ELN 电子实验记录本"
        if part != current_part:
            current_part = part
            pdf.add_section(Section(f"# {part}\n\n"))
        
        print(f"  📝 添加: {title}")
        
        # 读取内容
        content = filepath.read_text(encoding='utf-8')
        
        # 添加标题前缀
        section_content = f"## {title}\n\n{content}\n\n---\n\n"
        
        pdf.add_section(Section(section_content))
    
    # 保存 PDF
    pdf.save(str(OUTPUT_PDF))
    
    print(f"✅ PDF 生成完成: {OUTPUT_PDF}")
    
    # 显示文件大小
    size = OUTPUT_PDF.stat().st_size
    print(f"   文件大小: {size / 1024:.1f} KB")

if __name__ == "__main__":
    generate_pdf()
