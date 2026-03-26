#!/usr/bin/env python3
"""
生成带导航的 HTML 版本化学工作空间 - 黛青色系
"""

import os
import re
from pathlib import Path
from datetime import datetime

WORKSPACE_DIR = Path("/root/.openclaw/workspace/xx的xxx")
OUTPUT_HTML = Path("/root/.openclaw/workspace/xx的化学工作空间.html")

# 色卡2配色方案
COLORS = {
    'main_bg': '#2D4B48',      # 扁青 - 主体背景
    'sidebar_bg': '#243D3A',   # 稍深的扁青变体 - 边栏背景
    'accent': '#226B68',       # 繩色 - 强调色
    'accent_secondary': '#5A9B99',  # 扁青亮变体 - 副强调
    'text': '#FFFFFF',         # 浅青白 - 文字色
    'glass': 'rgba(255, 255, 255, 0.06)',  # 纯玻璃效果（几乎透明）
}

LINK_MAP = {}

def build_link_map():
    for f in sorted((WORKSPACE_DIR / 'xx的文献/按反应类型').glob('*.md')):
        LINK_MAP[f'按反应类型/{f.name}'] = f'#rxn_{sanitize_id(f.stem)}'
        LINK_MAP[f.name] = f'#rxn_{sanitize_id(f.stem)}'

    for f in sorted((WORKSPACE_DIR / 'xx的文献/按期刊').glob('*.md')):
        LINK_MAP[f'按期刊/{f.name}'] = f'#jnl_{sanitize_id(f.stem)}'
        LINK_MAP[f.name] = f'#jnl_{sanitize_id(f.stem)}'

    for f in sorted((WORKSPACE_DIR / 'xx的文献/按年份').glob('*.md')):
        LINK_MAP[f'按年份/{f.name}'] = f'#yr_{sanitize_id(f.stem)}'
        LINK_MAP[f.name] = f'#yr_{sanitize_id(f.stem)}'

    for f in sorted((WORKSPACE_DIR / 'xx的文献/文献库').rglob('*.md')):
        category = f.parent.name
        key = f'文献库/{category}/{f.name}'
        LINK_MAP[key] = f'#lib_{sanitize_id(category)}_{sanitize_id(f.stem)}'
        LINK_MAP[f.name] = f'#lib_{sanitize_id(category)}_{sanitize_id(f.stem)}'

    LINK_MAP['Sarpong_JACS_2022_Pyrimidine_to_Pyrazole.pdf'] = '#lib_skeletal_editing_skeletal_editing_of_pyrimidines'

    for f in sorted((WORKSPACE_DIR / 'xx的ELN/反应条件库').glob('*.md')):
        LINK_MAP[f.name] = f'#cond_{sanitize_id(f.stem)}'
        LINK_MAP[f'反应条件库/{f.name}'] = f'#cond_{sanitize_id(f.stem)}'

    for f in sorted((WORKSPACE_DIR / 'xx的ELN/数据分析').glob('*.md')):
        LINK_MAP[f.name] = f'#ana_{sanitize_id(f.stem)}'
        LINK_MAP[f'数据分析/{f.name}'] = f'#ana_{sanitize_id(f.stem)}'

    azd7986_dir = WORKSPACE_DIR / 'xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替'
    if (azd7986_dir / 'AZD7986_布瑞索卡替.md').exists():
        LINK_MAP['化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/AZD7986_布瑞索卡替.md'] = '#azd7986_main'
        LINK_MAP['AZD7986_布瑞索卡替.md'] = '#azd7986_main'
    if (azd7986_dir / 'INT-001_片段A.md').exists():
        LINK_MAP['化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-001_片段A.md'] = '#azd7986_frag_a'
        LINK_MAP['INT-001_片段A.md'] = '#azd7986_frag_a'
    if (azd7986_dir / 'INT-002_片段B.md').exists():
        LINK_MAP['化合物库/合成目标及其中间体/AZD7986_布瑞索卡替/INT-002_片段B.md'] = '#azd7986_frag_b'
        LINK_MAP['INT-002_片段B.md'] = '#azd7986_frag_b'

    LINK_MAP['实验记录/按化合物索引/按化合物索引.md'] = '#exp_by_compound'
    LINK_MAP['按化合物索引/按化合物索引.md'] = '#exp_by_compound'
    LINK_MAP['按化合物索引.md'] = '#exp_by_compound'
    LINK_MAP['实验记录/按时间索引/按时间索引.md'] = '#exp_by_time'
    LINK_MAP['按时间索引/按时间索引.md'] = '#exp_by_time'
    LINK_MAP['按时间索引.md'] = '#exp_by_time'
    LINK_MAP['文献总索引.md'] = '#literature_index'
    LINK_MAP['想法碎片.md'] = '#ideas'
    LINK_MAP['待读清单.md'] = '#reading_list'
    LINK_MAP['ELN总索引.md'] = '#eln_index'
    LINK_MAP['../文献总索引.md'] = '#literature_index'
    LINK_MAP['../ELN总索引.md'] = '#eln_index'

def read_md_file(filepath):
    if not filepath.exists():
        return ""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except:
        return ""

def sanitize_id(text):
    return re.sub(r'[^\w\-]', '_', text).lower()[:50]

def find_image_path(image_name, base_dir):
    possible_paths = [
        f'结构图/{image_name}.png',
        f'结构图/{image_name}.jpg',
        f'{image_name}.png',
        f'{image_name}.jpg',
    ]
    for path in possible_paths:
        if base_dir:
            full_path = base_dir / path
            if full_path.exists():
                try:
                    rel_path = full_path.relative_to(WORKSPACE_DIR / 'xx的ELN')
                    return f'xx的ELN/{rel_path}'
                except:
                    return path
    return None

def convert_links(content, base_dir=None):
    def replace_image_link(match):
        text = match.group(1)
        url = match.group(2)
        if '结构图' in url or '结构式' in url:
            img_name = Path(url).stem
            img_rel_path = find_image_path(img_name, base_dir)
            if img_rel_path:
                return f'<img src="{img_rel_path}" alt="{text}" class="structure-img" onclick="openLightbox(this)">'
        return f'[{text}]({url})'

    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_image_link, content)

    def replace_link(match):
        text = match.group(1)
        url = match.group(2)
        from urllib.parse import unquote
        url_decoded = unquote(url)
        if url.startswith('http://') or url.startswith('https://'):
            return f'[{text}]({url})'
        for pattern, anchor in LINK_MAP.items():
            if pattern in url_decoded or url_decoded.endswith(pattern) or url_decoded == pattern:
                return f'[{text}]({anchor})'
        if url.endswith('.pdf'):
            return f'[{text}]({url})'
        if url.endswith('.md'):
            return f'{text}'
        return f'[{text}]({url})'

    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', replace_link, content)
    return content

def md_to_html(content, base_dir=None):
    content = convert_links(content, base_dir)
    content = re.sub(r'(💡\s*推断[:：])(.+?)(?=\n|$)', r'<span class="inference">\1\2</span>', content)
    content = re.sub(r'(📌\s*建议[:：])(.+?)(?=\n|$)', r'<span class="suggestion">\1\2</span>', content)
    content = re.sub(r'(【推断】)(.+?)(?=\n|$)', r'<span class="inference">\1\2</span>', content)
    content = re.sub(r'(【建议】)(.+?)(?=\n|$)', r'<span class="suggestion">\1\2</span>', content)

    lines = content.split('\n')
    result = []
    in_table = False
    table_rows = []

    for line in lines:
        if '|' in line and not line.startswith('    ') and not line.startswith('\t'):
            if not in_table:
                in_table = True
                table_rows = []
            table_rows.append(line)
        else:
            if in_table:
                result.append(convert_table_to_html(table_rows))
                table_rows = []
                in_table = False
            result.append(line)

    if in_table and table_rows:
        result.append(convert_table_to_html(table_rows))

    content = '\n'.join(result)
    content = re.sub(r'```(\w+)?\n(.*?)```', r'<pre><code>\2</code></pre>', content, flags=re.DOTALL)
    content = re.sub(r'^###### (.+)$', r'<h6>\1</h6>', content, flags=re.MULTILINE)
    content = re.sub(r'^##### (.+)$', r'<h5>\1</h5>', content, flags=re.MULTILINE)
    content = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', content, flags=re.MULTILINE)
    content = re.sub(r'^### (.+)$', r'<h3>\1</h3>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.+)$', r'<h2>\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^# (.+)$', r'<h1>\1</h1>', content, flags=re.MULTILINE)
    content = re.sub(r'\*\*\*(.+?)\*\*\*', r'<strong><em>\1</em></strong>', content)
    content = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', content)
    content = re.sub(r'\*(.+?)\*', r'<em>\1</em>', content)

    lines = content.split('\n')
    new_lines = []
    in_ul = False
    in_ol = False

    for line in lines:
        ul_match = re.match(r'^[\s]*[-\*] (.+)$', line)
        ol_match = re.match(r'^[\s]*(\d+)\. (.+)$', line)

        if ul_match:
            if not in_ul:
                new_lines.append('<ul>')
                in_ul = True
            new_lines.append(f'<li>{ul_match.group(1)}</li>')
        elif ol_match:
            if not in_ol:
                new_lines.append('<ol>')
                in_ol = True
            new_lines.append(f'<li>{ol_match.group(1)}</li>')
        else:
            if in_ul:
                new_lines.append('</ul>')
                in_ul = False
            if in_ol:
                new_lines.append('</ol>')
                in_ol = False
            new_lines.append(line)

    if in_ul:
        new_lines.append('</ul>')
    if in_ol:
        new_lines.append('</ol>')

    content = '\n'.join(new_lines)
    content = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', content)
    content = re.sub(r'^---+$', '<hr>', content, flags=re.MULTILINE)

    lines = content.split('\n')
    new_lines = []
    in_quote = False

    for line in lines:
        if line.startswith('> '):
            if not in_quote:
                new_lines.append('<blockquote>')
                in_quote = True
            new_lines.append(line[2:])
        else:
            if in_quote:
                new_lines.append('</blockquote>')
                in_quote = False
            new_lines.append(line)

    if in_quote:
        new_lines.append('</blockquote>')

    content = '\n'.join(new_lines)

    paragraphs = content.split('\n\n')
    new_paragraphs = []
    for p in paragraphs:
        p = p.strip()
        if p and not p.startswith('<') and not p.startswith('---'):
            new_paragraphs.append(f'<p>{p}</p>')
        else:
            new_paragraphs.append(p)
    content = '\n\n'.join(new_paragraphs)

    return content

def convert_table_to_html(rows):
    if len(rows) < 2:
        return '<br>'.join(rows)

    html = ['<table>']

    for i, row in enumerate(rows):
        if re.match(r'^[\s]*[|]?\s*[-:]+\s*[|]', row):
            continue

        cells = [cell.strip() for cell in row.split('|') if cell.strip()]
        if not cells:
            continue

        tag = 'th' if i == 0 else 'td'
        html.append('<tr>')
        for cell in cells:
            cell_html = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', cell)
            if '已精读' in cell and tag == 'td':
                cell_html = cell_html.replace('✅ 已精读', '<a href="#status_read" class="status-tag read">✅ 已精读</a>')
                cell_html = cell_html.replace('已精读', '<a href="#status_read" class="status-tag read">已精读</a>')
            if '待阅读' in cell and tag == 'td':
                cell_html = cell_html.replace('📥 待阅读', '<a href="#status_unread" class="status-tag unread">📥 待阅读</a>')
                cell_html = cell_html.replace('待阅读', '<a href="#status_unread" class="status-tag unread">待阅读</a>')
            html.append(f'<{tag}>{cell_html}</{tag}>')
        html.append('</tr>')

    html.append('</table>')
    return '\n'.join(html)

def generate_html():
    build_link_map()

    sections = []

    sections.append({'type': 'part', 'title': '第一部分：文献库', 'id': 'part_1', 'content': ''})
    sections.append({'type': 'section', 'title': '文献总索引', 'id': 'literature_index', 'content': read_md_file(WORKSPACE_DIR / 'xx的文献/文献总索引.md')})
    sections.append({'type': 'section', 'title': '想法碎片', 'id': 'ideas', 'content': read_md_file(WORKSPACE_DIR / 'xx的文献/想法碎片.md')})
    sections.append({'type': 'section', 'title': '待读清单', 'id': 'reading_list', 'content': read_md_file(WORKSPACE_DIR / 'xx的文献/待读清单.md')})

    reaction_files = sorted((WORKSPACE_DIR / 'xx的文献/按反应类型').glob('*.md'))
    if reaction_files:
        sections.append({'type': 'category', 'title': '按反应类型分类', 'id': 'by_reaction', 'content': ''})
        for f in reaction_files:
            sections.append({'type': 'subsection', 'title': f.stem, 'id': sanitize_id(f'rxn_{f.stem}'), 'content': read_md_file(f)})

    journal_files = sorted((WORKSPACE_DIR / 'xx的文献/按期刊').glob('*.md'))
    if journal_files:
        sections.append({'type': 'category', 'title': '按期刊分类', 'id': 'by_journal', 'content': ''})
        for f in journal_files:
            sections.append({'type': 'subsection', 'title': f.stem, 'id': sanitize_id(f'jnl_{f.stem}'), 'content': read_md_file(f)})

    year_files = sorted((WORKSPACE_DIR / 'xx的文献/按年份').glob('*.md'))
    if year_files:
        sections.append({'type': 'category', 'title': '按年份分类', 'id': 'by_year', 'content': ''})
        for f in year_files:
            sections.append({'type': 'subsection', 'title': f.stem, 'id': sanitize_id(f'yr_{f.stem}'), 'content': read_md_file(f)})

    lib_files = sorted((WORKSPACE_DIR / 'xx的文献/文献库').rglob('*.md'))
    if lib_files:
        sections.append({'type': 'category', 'title': '文献库详情', 'id': 'library_detail', 'content': ''})
        for f in lib_files:
            category = f.parent.name
            sections.append({'type': 'subsection', 'title': f'{category}/{f.stem}', 'id': sanitize_id(f'lib_{category}_{f.stem}'), 'content': read_md_file(f)})

    sections.append({'type': 'part', 'title': '第二部分：ELN 电子实验记录本', 'id': 'part_2', 'content': ''})
    sections.append({'type': 'section', 'title': 'ELN总索引', 'id': 'eln_index', 'content': read_md_file(WORKSPACE_DIR / 'xx的ELN/ELN总索引.md')})

    condition_files = sorted((WORKSPACE_DIR / 'xx的ELN/反应条件库').glob('*.md'))
    if condition_files:
        sections.append({'type': 'category', 'title': '反应条件库', 'id': 'conditions', 'content': ''})
        for f in condition_files:
            sections.append({'type': 'subsection', 'title': f.stem, 'id': sanitize_id(f'cond_{f.stem}'), 'content': read_md_file(f)})

    azd7986_dir = WORKSPACE_DIR / 'xx的ELN/化合物库/合成目标及其中间体/AZD7986_布瑞索卡替'
    if (azd7986_dir / 'AZD7986_布瑞索卡替.md').exists():
        sections.append({'type': 'category', 'title': '化合物库 - AZD7986', 'id': 'compounds_azd7986', 'content': ''})
        sections.append({'type': 'subsection', 'title': 'AZD7986 布瑞索卡替', 'id': 'azd7986_main', 'content': read_md_file(azd7986_dir / 'AZD7986_布瑞索卡替.md'), 'base_dir': azd7986_dir})
        if (azd7986_dir / 'INT-001_片段A.md').exists():
            sections.append({'type': 'subsection', 'title': '片段 A (INT-001)', 'id': 'azd7986_frag_a', 'content': read_md_file(azd7986_dir / 'INT-001_片段A.md'), 'base_dir': azd7986_dir})
        if (azd7986_dir / 'INT-002_片段B.md').exists():
            sections.append({'type': 'subsection', 'title': '片段 B (INT-002)', 'id': 'azd7986_frag_b', 'content': read_md_file(azd7986_dir / 'INT-002_片段B.md'), 'base_dir': azd7986_dir})

    sections.append({'type': 'category', 'title': '实验记录', 'id': 'experiments', 'content': ''})
    
    # 新的实验记录模板格式
    exp_template_content = '''# 📋 实验记录模板

---

## 一. 基础信息

| 项目 | 内容 |
|------|------|
| **实验编号** | EXP-YYYYMMDD-NNN |
| **实验者** | |
| **合作者** | |
| **实验日期** | 年 月 日（起始）至 年 月 日（结束） |
| **项目/课题编号** | |
| **实验记录本编号** | |
| **关键词** | [例如：酯化、Fischer酯化、硝基苯甲酸] |

---

## 二. 实验目的与背景

### 主要目的
[简述本次合成想要得到的目标化合物及其用途]

### 反应方程式（主/副反应）

**主反应：**
(请用化学绘图软件绘制或清晰手绘)

**可能副反应：**
(如脱水、氧化、分解等)

### 反应机理
[可简述或绘制关键步骤，特别是新反应或复杂反应]

---

## 三. 实验前准备（化学品与仪器）

### 试剂列表

| 试剂名称 | 分子式 | 分子量 | 用量 | 当量 | 纯度 | 供应商 |
|---------|--------|--------|------|------|------|--------|
| | | | | | | |

### 设备列表

- [ ] 反应装置
- [ ] 纯化设备
- [ ] 分析仪器

### 安全评估与防护

**危险品：**
[列出主要危险试剂，如浓硫酸（强腐蚀）、乙醇（易燃）]

**防护措施：**
- [ ] 护目镜
- [ ] 实验服
- [ ] 丁腈手套
- [ ] 通风橱操作

**废弃物处理：**
[废液分类收集方式]

---

## 四. 实验操作步骤与实时观察记录

### 反应物料表

| | Reactants | Products |
|--|------------|----------|
| Formula（分子式） | | |
| MW（分子量） | | |
| Limiting?（限制条件） | | |
| Equivalents（当量） | | |
| Sample Mass（样品质量） | | |
| Expected Mass（理论质量） | | |
| Measured Mass（测量质量） | | |
| Volume（体积） | | |
| Density（密度） | | |
| Purity（纯度） | | |
| %Completion（转化率） | | |
| Reactant Moles（反应物摩尔量） | | |
| Product Moles（产品摩尔量） | | |
| %Yield（收率） | | |

### 操作记录表

| 时间 | 步骤描述 | 现象观察（颜色、状态、温度、沉淀、气体等） | 备注/问题 |
|------|---------|----------------------------------------|----------|
| | | | |

---

## 五. 产物纯化与表征

### 纯化方法

**方法：** [如：重结晶、柱层析、蒸馏等]

**溶剂/条件：** 

**过程：** 

**结果：** 

### 产率计算

- **理论产量：** 
- **实际产量：** 
- **产率：** 

### 物理性质

- **外观：** 
- **熔点/沸点：** 实测：___℃（文献值：___℃）

### 光谱/色谱数据

**1H NMR:**
[记录数据并附打印图谱]

**13C NMR:**
[记录数据并附打印图谱]

**IR:**
[记录数据并附打印图谱]

**HPLC/GC:**
[记录纯度及分析报告]

**质谱：**
[记录数据]

---

## 六. 结果分析与讨论

### 核心发现

| 评估项 | 结果 | 评价 |
|--------|------|------|
| 目标达成 | □ 完全达成 / □ 部分达成 / □ 未达成 | |
| 产物纯度 | □ 高 (>95%) / □ 中 (85-95%) / □ 低 (<85%) | |
| 产率 | □ 高 (>70%) / □ 中 (40-70%) / □ 低 (<40%) | |
| 重现性 | □ 优秀 / □ 良好 / □ 需优化 | |

### 关键数据总结

| 指标 | 数值 | 目标/文献值 | 偏差分析 |
|------|------|------------|----------|
| 产率 | ___% | ___% | |
| 纯度 | ___% | ___% | |
| 熔点 | ___℃ | ___℃ | |
| 反应时间 | ___h | ___h | |

### 💡 推断

**成功因素：**
[列出促成实验成功的关键操作或条件]

**问题根因：**
[如果实验未完全成功，分析问题原因]

**异常解释：**
[解释任何意外现象或结果]

### 📌 建议

**立即行动：**
- [ ] 

**条件优化：**
- [ ] 

**下一步实验：**
- [ ] 

### 经验总结

**做得好的：**

**需改进的：**

**学到的教训：**

---

**记录人签名：** _______________ **日期：** _______________

**审核人签名：** _______________ **日期：** _______________
'''
    
    sections.append({'type': 'subsection', 'title': '实验记录模板', 'id': 'exp_template', 'content': exp_template_content})
    
    # 实验列表示例（使用新格式）
    exp_list_content = '''# 📚 实验记录列表

## 按时间索引

| 实验编号 | 日期 | 目标化合物 | 反应类型 | 产率 | 状态 |
|---------|------|-----------|---------|------|------|
| EXP-20260325-001 | 2026-03-25 | 待记录 | - | - | 计划中 |

## 按化合物索引

### 合成目标

- AZD7986 (布瑞索卡替) - 待开始

### 中间体

- INT-001 (片段A) - 待开始
- INT-002 (片段B) - 待开始

---

💡 **提示：** 点击上方"实验记录模板"查看标准记录格式，新建实验时请复制模板并填写。
'''
    sections.append({'type': 'subsection', 'title': '实验记录列表', 'id': 'exp_list', 'content': exp_list_content})

    analysis_files = sorted((WORKSPACE_DIR / 'xx的ELN/数据分析').glob('*.md'))
    if analysis_files:
        sections.append({'type': 'category', 'title': '数据分析', 'id': 'analysis', 'content': ''})
        for f in analysis_files:
            sections.append({'type': 'subsection', 'title': f.stem, 'id': sanitize_id(f'ana_{f.stem}'), 'content': read_md_file(f)})

    nav_items = []
    for s in sections:
        if s['type'] == 'part':
            nav_items.append(f'<div class="nav-part" data-target="{s["id"]}"><a href="#{s["id"]}">{s["title"]}</a></div>')
        elif s['type'] == 'category':
            nav_items.append(f'<div class="nav-category" data-target="{s["id"]}"><a href="#{s["id"]}">{s["title"]}</a></div>')
        elif s['type'] == 'section':
            nav_items.append(f'<div class="nav-section" data-target="{s["id"]}"><a href="#{s["id"]}">{s["title"]}</a></div>')
        elif s['type'] == 'subsection':
            nav_items.append(f'<div class="nav-subsection" data-target="{s["id"]}"><a href="#{s["id"]}">{s["title"]}</a></div>')

    nav_html = '\n'.join(nav_items)

    content_html = []
    for s in sections:
        if s['type'] == 'part':
            is_highlight = '第一部分' in s['title'] or '第二部分' in s['title']
            highlight_class = ' highlight-left' if is_highlight else ''
            content_html.append(f'<div class="part{highlight_class}" id="{s["id"]}" data-section><h1>{s["title"]}</h1></div>')
        elif s['type'] == 'category':
            highlight_titles = ['按反应类型分类', '按期刊分类', '按年份分类', '文献库详情', '反应条件库', '化合物库', '实验记录', '数据分析']
            is_highlight = any(t in s['title'] for t in highlight_titles)
            highlight_class = ' highlight-left' if is_highlight else ''
            content_html.append(f'<div class="category{highlight_class}" id="{s["id"]}" data-section><h2>{s["title"]}</h2></div>')
        elif s['type'] == 'section':
            base_dir = s.get('base_dir')
            html_content = md_to_html(s['content'], base_dir)
            content_html.append(f'<div class="section" id="{s["id"]}" data-section><h2>{s["title"]}</h2>{html_content}</div>')
        elif s['type'] == 'subsection':
            base_dir = s.get('base_dir')
            html_content = md_to_html(s['content'], base_dir)
            content_html.append(f'<div class="subsection" id="{s["id"]}" data-section><h3>{s["title"]}</h3>{html_content}</div>')

    content_html = '\n'.join(content_html)

    c = COLORS
    html_template = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>xx的化学工作空间</title>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}

        body {{
            font-family: "Noto Serif SC", "Source Han Serif SC", "SimSun", serif;
            font-size: 14px;
            line-height: 1.6;
            color: {c['text']};
            background: {c['main_bg']};
        }}

        .container {{ display: flex; min-height: 100vh; }}

        /* 侧边导航 - 黛蓝 */
        .sidebar {{
            width: 260px;
            background: {c['sidebar_bg']};
            color: {c['text']};
            padding: 15px;
            position: fixed;
            height: 100vh;
            overflow-y: auto;
            z-index: 100;
            font-size: 13px;
            border-right: 1px solid rgba(255, 255, 255, 0.1);
        }}

        .sidebar h1 {{
            font-size: 16px;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 2px solid {c['accent_secondary']};
            color: {c['text']};
            font-weight: 600;
            font-family: "Noto Serif SC", serif;
        }}

        .sidebar a {{
            color: {c['text']};
            text-decoration: none;
            display: block;
            padding: 3px 0;
            font-size: 12px;
            transition: all 0.2s;
        }}

        .sidebar a:hover {{
            color: {c['accent_secondary']};
            padding-left: 5px;
        }}

        /* 导航高亮 */
        .nav-part {{ margin-top: 10px; font-weight: bold; font-size: 13px; }}
        .nav-part a {{ color: {c['text']}; font-size: 13px; }}
        .nav-part.active > a {{ color: {c['accent_secondary']}; font-weight: bold; }}

        .nav-category {{ margin-top: 6px; margin-left: 8px; font-weight: 600; }}
        .nav-category.active > a {{ color: {c['accent_secondary']}; }}

        .nav-section {{ margin-left: 8px; }}
        .nav-section.active > a {{ color: {c['accent_secondary']}; }}

        .nav-subsection {{ margin-left: 16px; font-size: 11px; }}
        .nav-subsection.active > a {{ color: {c['accent_secondary']}; }}

        /* 主内容区 */
        .main {{
            margin-left: 260px;
            width: calc(100vw - 260px);
            padding: 30px 40px;
            background: {c['main_bg']};
            min-height: 100vh;
            box-sizing: border-box;
        }}

        .header {{
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.85) 0%, rgba(55, 70, 68, 0.6) 100%);
            color: {c['text']};
            padding: 25px 40px;
            margin: 0 auto 25px auto;
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 12px 32px rgba(0, 0, 0, 0.4), 0 0 0 1px rgba(255,255,255,0.18), inset 0 1px 0 rgba(255,255,255,0.18);
            width: 100%;
            max-width: 900px;
            box-sizing: border-box;
        }}

        .header h1 {{
            font-size: 28px;
            margin-bottom: 8px;
            font-weight: 600;
            letter-spacing: 0.5px;
            font-family: "Noto Serif SC", serif;
        }}

        .header .meta {{
            opacity: 0.7;
            font-size: 12px;
            color: {c['text']};
            font-family: "Helvetica Neue", Arial, sans-serif;
        }}

        /* 内容样式 - 纯玻璃磨砂卡片（本身无色，透过背景） */
        .part {{
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.65) 0%, rgba(55, 70, 68, 0.45) 100%);
            color: {c['text']};
            padding: 20px 40px;
            margin: 25px auto;
            width: 100%;
            max-width: 900px;
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35), 0 0 0 1px rgba(255,255,255,0.15), inset 0 1px 0 rgba(255,255,255,0.15);
            box-sizing: border-box;
        }}

        .part h1 {{ font-size: 22px; margin: 0; font-weight: 600; font-family: "Noto Serif SC", serif; }}

        .category {{
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.7) 0%, rgba(55, 70, 68, 0.4) 100%);
            padding: 12px 40px;
            margin: 20px auto 15px auto;
            width: 100%;
            max-width: 900px;
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3), 0 0 0 1px rgba(255,255,255,0.12), inset 0 1px 0 rgba(255,255,255,0.12);
            box-sizing: border-box;
        }}

        .category h2 {{
            margin: 0;
            color: {c['text']};
            font-size: 16px;
            font-weight: 600;
            font-family: "Noto Serif SC", serif;
        }}
        
        /* 高亮居左卡片 - 橙色文字 + 暗橙色边框 */
        .part.highlight-left,
        .category.highlight-left {{
            margin-left: 0 !important;
            margin-right: auto !important;
            border: 2px solid #c45a2e !important;
            box-shadow: 0 8px 24px rgba(196, 90, 46, 0.25), inset 0 1px 0 rgba(255,255,255,0.1) !important;
        }}
        
        .part.highlight-left h1,
        .category.highlight-left h2 {{
            color: #ff6f3c !important;
            font-size: 22px;
        }}

        .section {{
            margin: 15px auto;
            width: 100%;
            max-width: 900px;
            padding: 20px 40px;
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.7) 0%, rgba(55, 70, 68, 0.4) 100%);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35), 0 0 0 1px rgba(255,255,255,0.15), inset 0 1px 0 rgba(255,255,255,0.15);
            box-sizing: border-box;
        }}

        .section h2 {{
            color: {c['text']};
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            padding-bottom: 8px;
            margin-bottom: 15px;
            font-size: 18px;
            font-weight: 600;
            font-family: "Noto Serif SC", serif;
        }}

        .subsection {{
            margin: 12px auto;
            width: 100%;
            max-width: 850px;
            padding: 15px 35px;
            box-sizing: border-box;
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.5) 0%, rgba(55, 70, 68, 0.35) 100%);
            border-radius: 16px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(255,255,255,0.1), inset 0 1px 0 rgba(255,255,255,0.1);
        }}

        .subsection h3 {{
            color: {c['text']};
            margin-bottom: 10px;
            font-size: 15px;
            font-weight: 600;
            font-family: "Noto Serif SC", serif;
        }}

        /* 表格样式 - 强玻璃效果 */
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0; width: 100%;
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.7) 0%, rgba(55, 70, 68, 0.4) 100%);
            font-size: 13px;
            border-radius: 16px;
            overflow: hidden;
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
        }}

        th, td {{
            padding: 10px 12px;
            text-align: left;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
            color: #FFFFFF;
        }}

        th {{
            background: rgba(55, 70, 68, 0.9);
            color: #FFFFFF;
            font-weight: 600;
            font-size: 12px;
            letter-spacing: 0.5px;
            font-family: "Helvetica Neue", Arial, sans-serif;
        }}

        tr:hover {{ background: rgba(55, 70, 68, 0.3); }}

        /* 标题 */
        h1 {{ font-size: 22px; margin: 12px 0 8px 0; color: {c['text']}; font-family: "Noto Serif SC", serif; }}
        h2 {{ font-size: 18px; margin: 10px 0 6px 0; color: {c['text']}; font-family: "Noto Serif SC", serif; }}
        h3 {{ font-size: 15px; margin: 8px 0 4px 0; color: {c['text']}; font-family: "Noto Serif SC", serif; }}
        h4 {{ font-size: 14px; margin: 6px 0 4px 0; color: {c['text']}; font-family: "Noto Serif SC", serif; }}

        /* 段落和列表 */
        p {{ margin: 8px 0; line-height: 1.6; color: {c['text']}; font-family: "Noto Serif SC", serif; }}
        ul, ol {{ margin: 10px 0; padding-left: 25px; line-height: 1.6; color: {c['text']}; }}
        li {{ margin: 4px 0; font-family: "Noto Serif SC", serif; }}

        pre {{
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.7) 0%, rgba(55, 70, 68, 0.5) 100%);
            color: {c['text']};
            padding: 15px;
            border-radius: 16px;
            overflow-x: auto;
            margin: 12px 0; width: 100%;
            font-size: 12px;
            border: 1px solid rgba(255, 255, 255, 0.25);
            font-family: "Consolas", "Monaco", monospace;
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(255,255,255,0.1), inset 0 1px 0 rgba(255,255,255,0.1);
        }}

        code {{ font-family: "Consolas", "Monaco", monospace; font-size: 12px; }}

        p code {{
            background: rgba(55, 70, 68, 0.6);
            padding: 2px 6px;
            border-radius: 4px;
            color: {c['text']};
            border: 1px solid rgba(255, 255, 255, 0.25);
        }}

        a {{
            color: #FFFFFF;
            text-decoration: underline;
            text-decoration-color: rgba(255, 255, 255, 0.5);
            transition: all 0.2s;
            font-family: "Helvetica Neue", Arial, sans-serif;
        }}

        a:hover {{
            opacity: 0.9;
            text-decoration-color: rgba(255, 255, 255, 0.9);
        }}

        hr {{ border: none; border-top: 1px solid rgba(255, 255, 255, 0.1); margin: 20px 0; }}

        blockquote {{
            border: 1px solid rgba(255, 255, 255, 0.25);
            padding: 15px 20px;
            margin: 15px 0;
            border-radius: 12px;
            background: rgba(55, 70, 68, 0.3); width: 100%;
            color: {c['text']};
            font-size: 14px;
            line-height: 1.6;
            font-style: italic;
            font-family: "Noto Serif SC", serif;
        }}

        /* 状态标签 */
        .status-tag {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 16px;
            font-size: 12px;
            text-decoration: none;
            font-weight: 500;
            transition: all 0.2s;
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
        }}

        .status-tag:hover {{
            text-decoration: none;
            transform: translateY(-1px);
            box-shadow: 0 2px 8px rgba(0,0,0,0.2);
        }}

        .status-tag.read {{
            background: rgba(55, 70, 68, 0.6);
            color: {c['text']};
            border: 1px solid rgba(255, 255, 255, 0.15);
        }}
        
        .status-tag.unread {{
            background: rgba(55, 70, 68, 0.4);
            color: {c['text']};
            border: 1px solid rgba(255, 255, 255, 0.15);
        }}

        /* 推断和建议 */
        .inference {{ color: {c['text']}; font-weight: 600; background: rgba(55, 70, 68, 0.5); padding: 2px 6px; border-radius: 4px; border: 1px solid rgba(255, 255, 255, 0.1); }}
        .suggestion {{ color: {c['text']}; font-weight: 600; background: rgba(55, 70, 68, 0.4); padding: 2px 6px; border-radius: 4px; border: 1px solid rgba(255, 255, 255, 0.1); }}

        /* 结构图 */
        .structure-img {{
            max-width: 300px;
            max-height: 200px;
            cursor: pointer;
            border: 2px solid rgba(255, 255, 255, 0.2);
            border-radius: 16px;
            padding: 8px;
            background: linear-gradient(135deg, rgba(55, 70, 68, 0.7) 0%, rgba(55, 70, 68, 0.4) 100%);
            transition: all 0.3s;
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25), 0 0 0 1px rgba(255,255,255,0.1), inset 0 1px 0 rgba(255,255,255,0.1);
        }}

        .structure-img:hover {{
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35), 0 0 0 1px rgba(255,255,255,0.15), inset 0 1px 0 rgba(255,255,255,0.15);
            border-color: {c['accent_secondary']};
            transform: translateY(-2px);
        }}

        /* 图片放大遮罩 */
        .lightbox {{
            display: none;
            position: fixed;
            top: 0; left: 0;
            width: 100%; height: 100%;
            background: rgba(55, 70, 68, 0.98);
            z-index: 1000;
            justify-content: center; align-items: center;
            backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
            -webkit-backdrop-filter: blur(20px) saturate(120%) brightness(1.02) contrast(1.02);
        }}

        .lightbox.active {{ display: flex; }}
        .lightbox img {{ max-width: 90%; max-height: 90%; object-fit: contain; border-radius: 12px; box-shadow: 0 10px 40px rgba(0,0,0,0.5); }}
        .lightbox-close {{ position: absolute; top: 30px; right: 50px; color: {c['text']}; font-size: 50px; cursor: pointer; transition: color 0.2s; }}
        .lightbox-close:hover {{ color: {c['accent_secondary']}; }}

        /* 打印按钮 */
        .print-btn {{
            position: fixed;
            bottom: 25px; right: 25px;
            background: {c['accent_secondary']};
            color: {c['text']};
            border: none;
            padding: 14px 28px;
            border-radius: 16px;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(0,0,0,0.4);
            transition: all 0.3s;
            z-index: 200;
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
        }}

        .print-btn:hover {{
            background: {c['sidebar_bg']};
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(0,0,0,0.5);
        }}

        /* 高亮居左卡片 - 橙色文字 + 暗橙色边框 */
        .part.highlight-left,
        .category.highlight-left {{
            margin-left: 0 !important;
            margin-right: auto !important;
            border: 2px solid #c45a2e !important;
            box-shadow: 0 8px 24px rgba(196, 90, 46, 0.25), inset 0 1px 0 rgba(255,255,255,0.1) !important;
        }}
        
        .part.highlight-left h1,
        .category.highlight-left h2 {{
            color: #ff6f3c !important;
            font-size: 22px;
        }}

        @media print {{
            .sidebar {{ display: none; }}
            .main {{ margin-left: 0; padding: 20px; background: #fff; color: #333; }}
            .print-btn {{ display: none; }}
            .lightbox {{ display: none; }}
            body {{ background: #fff; color: #333; }}
            .section, .subsection {{ background: #f5f5f5; border: 1px solid #ddd; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <nav class="sidebar">
            <h1>📚 目录导航</h1>
            {nav_html}
        </nav>

        <main class="main">
            <div class="header">
                <h1>xx的化学工作空间</h1>
                <div class="meta">
                    生成时间: {datetime.now().strftime('%Y年%m月%d日 %H:%M')} |
                    共 {len([s for s in sections if s['type'] in ['section', 'subsection']])} 个文档
                </div>
            </div>

            {content_html}
        </main>
    </div>

    <div class="lightbox" id="lightbox" onclick="closeLightbox()">
        <span class="lightbox-close">&times;</span>
        <img src="" alt="放大图片" id="lightbox-img">
    </div>

    <button class="print-btn" onclick="window.print()">🖨️ 打印 / 另存为PDF</button>

    <script>
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {{
            anchor.addEventListener('click', function (e) {{
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {{
                    target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
                }}
            }});
        }});

        const sections = document.querySelectorAll('[data-section]');
        const navItems = document.querySelectorAll('.sidebar div[data-target]');

        function highlightNav() {{
            let current = '';
            sections.forEach(section => {{
                const sectionTop = section.offsetTop;
                if (pageYOffset >= sectionTop - 100) {{
                    current = section.getAttribute('id');
                }}
            }});

            navItems.forEach(item => {{
                item.classList.remove('active');
                if (item.getAttribute('data-target') === current) {{
                    item.classList.add('active');
                }}
            }});
        }}

        window.addEventListener('scroll', highlightNav);
        highlightNav();

        function openLightbox(img) {{
            const lightbox = document.getElementById('lightbox');
            const lightboxImg = document.getElementById('lightbox-img');
            lightboxImg.src = img.src;
            lightbox.classList.add('active');
        }}

        function closeLightbox() {{
            document.getElementById('lightbox').classList.remove('active');
        }}
    </script>
</body>
</html>'''

    with open(OUTPUT_HTML, 'w', encoding='utf-8') as f:
        f.write(html_template)

    print(f"✅ HTML 生成完成: {OUTPUT_HTML}")
    print(f"   包含 {len(sections)} 个章节")
    print(f"   文件大小: {OUTPUT_HTML.stat().st_size // 1024} KB")

if __name__ == "__main__":
    generate_html()
