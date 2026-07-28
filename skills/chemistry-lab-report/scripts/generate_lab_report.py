#!/usr/bin/env python3
"""化学实验记录生成器
根据JSON数据生成HTML格式的实验记录单。
"""

import json
import sys
import re
from pathlib import Path
from datetime import datetime


def escape_html(text):
    if not text:
        return ''
    return (text
            .replace('&', '&amp;')
            .replace('<', '&lt;')
            .replace('>', '&gt;')
            .replace('"', '&quot;'))


def render_reagent_table(reagents):
    if not reagents or len(reagents) == 0:
        return '<p class="empty">暂无试剂数据</p>'
    
    rows = []
    for r in reagents:
        rows.append(f"""<tr>
            <td>{escape_html(r.get('name', ''))}</td>
            <td>{escape_html(r.get('use', ''))}</td>
            <td>{escape_html(r.get('cas', ''))}</td>
            <td>{escape_html(r.get('batch', ''))}</td>
            <td>{escape_html(r.get('mw', ''))}</td>
            <td>{escape_html(r.get('eq', ''))}</td>
            <td>{escape_html(r.get('amount', ''))}</td>
            <td>{escape_html(r.get('source', ''))}</td>
            <td>{escape_html(r.get('note', ''))}</td>
        </tr>""")
    
    return f"""<table class="reagent-table-view">
        <thead><tr>
            <th>名称</th><th>用途</th><th>CAS号</th><th>批号</th>
            <th>分子量</th><th>当量</th><th>投料量</th><th>来源</th><th>备注</th>
        </tr></thead>
        <tbody>{''.join(rows)}</tbody>
    </table>"""


def render_step_table(steps):
    if not steps or len(steps) == 0:
        return '<p class="empty">暂无步骤数据</p>'
    
    rows = []
    for s in steps:
        rows.append(f"""<tr>
            <td>{escape_html(s.get('num', ''))}</td>
            <td>{escape_html(s.get('action', ''))}</td>
            <td>{escape_html(s.get('observation', ''))}</td>
        </tr>""")
    
    return f"""<table class="step-table-view">
        <thead><tr><th>步骤</th><th>操作内容</th><th>观察现象</th></tr></thead>
        <tbody>{''.join(rows)}</tbody>
    </table>"""


def format_text(text):
    if not text:
        return '<em class="empty">无内容</em>'
    return escape_html(text).replace('\n', '<br>')


def generate_record(data):
    """生成单条实验记录详情HTML"""
    
    record = {
        'title': data.get('title', ''),
        'purpose': data.get('purpose', ''),
        'project': data.get('project', ''),
        'date': data.get('date', ''),
        'reagents': data.get('reagents', []),
        'steps': data.get('steps', []),
        'results': data.get('results', ''),
        'notes': data.get('notes', '')
    }
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape_html(record['title'])}</title>
    <style>
        :root {{
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --danger: #dc2626;
            --success: #16a34a;
            --bg: #f8fafc;
            --card: #ffffff;
            --text: #1e293b;
            --text-secondary: #64748b;
            --border: #e2e8f0;
            --shadow: 0 1px 3px rgba(0,0,0,0.1);
            --shadow-lg: 0 4px 6px -1px rgba(0,0,0,0.1);
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg); color: var(--text); line-height: 1.6;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 20px; }}
        header {{
            display: flex; justify-content: space-between; align-items: center;
            margin-bottom: 24px; padding-bottom: 16px; border-bottom: 2px solid var(--border);
        }}
        header h1 {{ font-size: 1.8rem; color: var(--primary); }}
        .record-detail {{
            background: var(--card); border-radius: 12px; padding: 24px; box-shadow: var(--shadow);
        }}
        .detail-header {{
            display: flex; justify-content: space-between; align-items: start;
            margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--border);
        }}
        .detail-title-section h2 {{ font-size: 1.5rem; margin-bottom: 8px; }}
        .detail-meta {{ display: flex; gap: 12px; align-items: center; }}
        .detail-date {{ color: var(--text-secondary); font-size: 0.875rem; }}
        .detail-project {{
            background: #eff6ff; color: var(--primary); padding: 2px 10px;
            border-radius: 12px; font-size: 0.75rem; font-weight: 500;
        }}
        .detail-content {{ display: flex; flex-direction: column; gap: 20px; margin-bottom: 24px; }}
        .detail-section h3 {{
            font-size: 1rem; color: var(--text-secondary); margin-bottom: 8px;
            padding-bottom: 4px; border-bottom: 1px solid var(--border);
        }}
        .detail-text {{ font-size: 0.95rem; line-height: 1.7; white-space: pre-wrap; }}
        .detail-text .empty {{ color: var(--text-secondary); font-style: italic; }}
        .reagent-table-view {{
            width: 100%; border-collapse: collapse; font-size: 0.875rem;
            border-radius: 8px; overflow: hidden; border: 1px solid var(--border);
        }}
        .reagent-table-view th, .reagent-table-view td {{
            padding: 10px 10px; border-bottom: 1px solid var(--border); color: var(--text); font-size: 0.875rem;
        }}
        .reagent-table-view tr:last-child td {{ border-bottom: none; }}
        .reagent-table-view tr:hover {{ background: #f8fafc; }}
        .detail-purpose {{ font-size: 0.95rem; color: var(--text-secondary); margin-top: 4px; }}
        .step-table-view {{
            width: 100%; border-collapse: collapse; font-size: 0.875rem;
            border-radius: 8px; overflow: hidden; border: 1px solid var(--border);
        }}
        .step-table-view th, .step-table-view td {{
            padding: 10px 12px; border-bottom: 1px solid var(--border); color: var(--text); font-size: 0.875rem;
        }}
        .step-table-view th {{
            background: var(--bg); font-weight: 500; color: var(--text-secondary);
            font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em;
        }}
        .step-table-view tr:last-child td {{ border-bottom: none; }}
        .step-table-view tr:hover {{ background: #f8fafc; }}
        .empty {{ color: var(--text-secondary); font-style: italic; }}
        @media (max-width: 768px) {{
            .detail-header {{ flex-direction: column; gap: 12px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>化学实验记录</h1>
            <span class="detail-date">{record['date']}</span>
        </header>
        <div class="record-detail">
            <div class="detail-header">
                <div class="detail-title-section">
                    <h2>{escape_html(record['title'])}</h2>
                    <div class="detail-meta">
                        <span class="detail-date">{record['date']}</span>
                        {f'<span class="detail-project">{escape_html(record["project"])}</span>' if record['project'] else ''}
                    </div>
                    {f'<div class="detail-purpose">实验目的：{escape_html(record["purpose"])}</div>' if record['purpose'] else ''}
                </div>
            </div>
            <div class="detail-content">
                {f'''<div class="detail-section">
                    <h3>实验目的</h3>
                    <div class="detail-text">{escape_html(record['purpose'])}</div>
                </div>''' if record['purpose'] else ''}
                <div class="detail-section">
                    <h3>反应条件</h3>
                    <div class="detail-reagent-table">{render_reagent_table(record['reagents'])}</div>
                </div>
                <div class="detail-section">
                    <h3>实验步骤与现象</h3>
                    <div class="detail-step-table">{render_step_table(record['steps'])}</div>
                </div>
                <div class="detail-section">
                    <h3>结果与分析</h3>
                    <div class="detail-text">{format_text(record['results'])}</div>
                </div>
                <div class="detail-section">
                    <h3>备注</h3>
                    <div class="detail-text">{format_text(record['notes'])}</div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>"""
    
    return html


def generate_notebook(records):
    """生成完整实验记录本HTML（包含列表和详情）"""
    
    # 生成记录卡片列表
    record_cards = []
    for record in records:
        record_cards.append(f"""<div class="record-card" onclick="showRecordDetail('{record.get('id', '')}')">
            <div class="record-header">
                <h3 class="record-title">{escape_html(record.get('title', ''))}</h3>
                <span class="record-date">{record.get('date', '')}</span>
            </div>
            <div class="record-meta">
                {f'<span class="project-tag">{escape_html(record.get("project", ""))}</span>' if record.get('project') else ''}
                <span class="file-count">{len(record.get('attachments', []))} 附件</span>
            </div>
            <div class="record-preview">
                {f'<div class="preview-line">{escape_html(record.get("purpose", "")[:100])}</div>' if record.get('purpose') else ''}
            </div>
        </div>""")
    
    # 生成项目筛选列表
    projects = sorted(set(r.get('project') for r in records if r.get('project')))
    project_items = [f'<div class="project-item" onclick="filterByProject(\'{escape_html(p)}\')">{escape_html(p)}</div>' for p in projects]
    
    # 生成详情页面（每个记录一个隐藏的div）
    record_details = []
    for record in records:
        record_details.append(f"""<div id="detail-{record.get('id', '')}" class="record-detail hidden">
            <div class="detail-header">
                <div class="detail-title-section">
                    <h2>{escape_html(record.get('title', ''))}</h2>
                    <div class="detail-meta">
                        <span class="detail-date">{record.get('date', '')}</span>
                        {f'<span class="detail-project">{escape_html(record.get("project", ""))}</span>' if record.get('project') else ''}
                    </div>
                    {f'<div class="detail-purpose">实验目的：{escape_html(record.get("purpose", ""))}</div>' if record.get('purpose') else ''}
                </div>
                <div class="detail-actions">
                    <button onclick="showList()" class="btn-secondary">返回列表</button>
                </div>
            </div>
            <div class="detail-content">
                {f'''<div class="detail-section">
                    <h3>实验目的</h3>
                    <div class="detail-text">{escape_html(record.get('purpose', ''))}</div>
                </div>''' if record.get('purpose') else ''}
                <div class="detail-section">
                    <h3>反应条件</h3>
                    <div class="detail-reagent-table">{render_reagent_table(record.get('reagents', []))}</div>
                </div>
                <div class="detail-section">
                    <h3>实验步骤与现象</h3>
                    <div class="detail-step-table">{render_step_table(record.get('steps', []))}</div>
                </div>
                <div class="detail-section">
                    <h3>结果与分析</h3>
                    <div class="detail-text">{format_text(record.get('results', ''))}</div>
                </div>
                <div class="detail-section">
                    <h3>备注</h3>
                    <div class="detail-text">{format_text(record.get('notes', ''))}</div>
                </div>
            </div>
        </div>""")
    
    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>化学实验记录本</title>
    <style>
        :root {{
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --danger: #dc2626;
            --success: #16a34a;
            --bg: #f8fafc;
            --card: #ffffff;
            --text: #1e293b;
            --text-secondary: #64748b;
            --border: #e2e8f0;
            --shadow: 0 1px 3px rgba(0,0,0,0.1);
            --shadow-lg: 0 4px 6px -1px rgba(0,0,0,0.1);
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: var(--bg); color: var(--text); line-height: 1.6;
        }}
        .container {{ max-width: 1400px; margin: 0 auto; padding: 20px; }}
        header {{
            display: flex; justify-content: space-between; align-items: center;
            margin-bottom: 24px; padding-bottom: 16px; border-bottom: 2px solid var(--border);
        }}
        header h1 {{ font-size: 1.8rem; color: var(--primary); }}
        .main-layout {{ display: grid; grid-template-columns: 240px 1fr; gap: 24px; }}
        .sidebar {{
            background: var(--card); border-radius: 12px; padding: 16px;
            box-shadow: var(--shadow); height: fit-content; position: sticky; top: 20px;
        }}
        .stats {{ margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid var(--border); }}
        .stat-item {{ display: flex; flex-direction: column; align-items: center; }}
        .stat-number {{ font-size: 2.5rem; font-weight: 700; color: var(--primary); }}
        .stat-label {{ font-size: 0.875rem; color: var(--text-secondary); }}
        .filter-section h3 {{
            font-size: 0.875rem; color: var(--text-secondary); margin-bottom: 12px;
            text-transform: uppercase; letter-spacing: 0.05em;
        }}
        .project-list {{ display: flex; flex-direction: column; gap: 4px; }}
        .project-item {{
            padding: 8px 12px; border-radius: 6px; cursor: pointer; font-size: 0.875rem; transition: all 0.2s;
        }}
        .project-item:hover {{ background: #eff6ff; color: var(--primary); }}
        .no-projects {{ font-size: 0.875rem; color: var(--text-secondary); font-style: italic; }}
        .record-list {{ display: flex; flex-direction: column; gap: 12px; }}
        .empty-state {{
            text-align: center; padding: 60px 20px; color: var(--text-secondary); font-size: 1.1rem;
        }}
        .record-card {{
            background: var(--card); border-radius: 12px; padding: 16px 20px;
            box-shadow: var(--shadow); cursor: pointer; transition: all 0.2s; border: 1px solid transparent;
        }}
        .record-card:hover {{ box-shadow: var(--shadow-lg); border-color: var(--primary); transform: translateY(-1px); }}
        .record-header {{ display: flex; justify-content: space-between; align-items: start; margin-bottom: 8px; }}
        .record-title {{ font-size: 1.1rem; font-weight: 600; color: var(--text); }}
        .record-date {{ font-size: 0.875rem; color: var(--text-secondary); white-space: nowrap; }}
        .record-meta {{ display: flex; gap: 12px; align-items: center; margin-bottom: 8px; }}
        .project-tag {{
            background: #eff6ff; color: var(--primary); padding: 2px 10px;
            border-radius: 12px; font-size: 0.75rem; font-weight: 500;
        }}
        .file-count {{ font-size: 0.75rem; color: var(--text-secondary); }}
        .record-preview {{ font-size: 0.875rem; color: var(--text-secondary); }}
        .preview-line {{ overflow: hidden; text-overflow: ellipsis; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; }}
        .record-detail {{
            background: var(--card); border-radius: 12px; padding: 24px; box-shadow: var(--shadow);
        }}
        .detail-header {{
            display: flex; justify-content: space-between; align-items: start;
            margin-bottom: 24px; padding-bottom: 16px; border-bottom: 1px solid var(--border);
        }}
        .detail-title-section h2 {{ font-size: 1.5rem; margin-bottom: 8px; }}
        .detail-meta {{ display: flex; gap: 12px; align-items: center; }}
        .detail-date {{ color: var(--text-secondary); font-size: 0.875rem; }}
        .detail-project {{
            background: #eff6ff; color: var(--primary); padding: 2px 10px;
            border-radius: 12px; font-size: 0.75rem; font-weight: 500;
        }}
        .detail-actions {{ display: flex; gap: 8px; }}
        .detail-content {{ display: flex; flex-direction: column; gap: 20px; margin-bottom: 24px; }}
        .detail-section h3 {{
            font-size: 1rem; color: var(--text-secondary); margin-bottom: 8px;
            padding-bottom: 4px; border-bottom: 1px solid var(--border);
        }}
        .detail-text {{ font-size: 0.95rem; line-height: 1.7; white-space: pre-wrap; }}
        .detail-text .empty {{ color: var(--text-secondary); font-style: italic; }}
        .reagent-table-view {{
            width: 100%; border-collapse: collapse; font-size: 0.875rem;
            border-radius: 8px; overflow: hidden; border: 1px solid var(--border);
        }}
        .reagent-table-view th, .reagent-table-view td {{
            padding: 10px 10px; border-bottom: 1px solid var(--border); color: var(--text); font-size: 0.875rem;
        }}
        .reagent-table-view tr:last-child td {{ border-bottom: none; }}
        .reagent-table-view tr:hover {{ background: #f8fafc; }}
        .detail-purpose {{ font-size: 0.95rem; color: var(--text-secondary); margin-top: 4px; }}
        .step-table-view {{
            width: 100%; border-collapse: collapse; font-size: 0.875rem;
            border-radius: 8px; overflow: hidden; border: 1px solid var(--border);
        }}
        .step-table-view th, .step-table-view td {{
            padding: 10px 12px; border-bottom: 1px solid var(--border); color: var(--text); font-size: 0.875rem;
        }}
        .step-table-view th {{
            background: var(--bg); font-weight: 500; color: var(--text-secondary);
            font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em;
        }}
        .step-table-view tr:last-child td {{ border-bottom: none; }}
        .step-table-view tr:hover {{ background: #f8fafc; }}
        .btn-secondary {{
            background: var(--bg); color: var(--text); border: 1px solid var(--border);
            padding: 8px 16px; border-radius: 8px; font-size: 14px; cursor: pointer; transition: all 0.2s;
        }}
        .btn-secondary:hover {{ background: var(--border); }}
        .hidden {{ display: none !important; }}
        @media (max-width: 768px) {{
            .main-layout {{ grid-template-columns: 1fr; }}
            .sidebar {{ position: static; }}
            .detail-header {{ flex-direction: column; gap: 12px; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>化学实验记录本</h1>
        </header>
        <div class="main-layout">
            <aside class="sidebar">
                <div class="stats">
                    <div class="stat-item">
                        <span class="stat-number">{len(records)}</span>
                        <span class="stat-label">总记录</span>
                    </div>
                </div>
                <div class="filter-section">
                    <h3>按项目筛选</h3>
                    <div id="projectFilter" class="project-list">
                        {''.join(project_items) if project_items else '<div class="no-projects">暂无项目</div>'}
                    </div>
                </div>
            </aside>
            <main class="content">
                <div id="recordList" class="record-list">
                    {''.join(record_cards) if record_cards else '<div class="empty-state">暂无实验记录</div>'}
                </div>
                {''.join(record_details)}
            </main>
        </div>
    </div>
    <script>
        function showRecordDetail(id) {{
            document.getElementById('recordList').classList.add('hidden');
            document.getElementById('detail-' + id).classList.remove('hidden');
        }}
        function showList() {{
            document.getElementById('recordList').classList.remove('hidden');
            document.querySelectorAll('.record-detail').forEach(d => d.classList.add('hidden'));
        }}
        function filterByProject(project) {{
            document.querySelectorAll('.record-card').forEach(card => {{
                const cardProject = card.querySelector('.project-tag');
                if (cardProject && cardProject.textContent === project) {{
                    card.style.display = '';
                }} else {{
                    card.style.display = 'none';
                }}
            }});
        }}
    </script>
</body>
</html>"""
    
    return html


def main():
    if len(sys.argv) < 3:
        print("Usage: generate_lab_report.py <input.json> <output.html> [--notebook]")
        print("  --notebook: Generate full notebook with list view instead of single record")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    notebook_mode = '--notebook' in sys.argv
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    if notebook_mode:
        if isinstance(data, list):
            html = generate_notebook(data)
        else:
            html = generate_notebook([data])
    else:
        if isinstance(data, list):
            html = generate_record(data[0])
        else:
            html = generate_record(data)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"Generated: {output_file}")


if __name__ == '__main__':
    main()
