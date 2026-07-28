#!/usr/bin/env python3
"""Batch extract all remaining WuXi SOP chapters from 药康宝典 DOCX files."""

import zipfile
from xml.etree import ElementTree as ET
import glob, os, re

OUT_DIR = "/root/.openclaw/workspace/memory/药明康德SOP"
os.makedirs(OUT_DIR, exist_ok=True)

def extract_docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read('word/document.xml')
    root = ET.fromstring(xml)
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    texts = []
    for p in root.findall('.//w:p', ns):
        para = ''.join(t.text for t in p.findall('.//w:t', ns) if t.text)
        if para.strip():
            texts.append(para)
    return '\n'.join(texts)

def split_by_headings(text):
    """Split text by major headings (lines starting with digits or Chinese numbers)."""
    lines = text.split('\n')
    chapters = []
    current = []
    current_title = "前言"
    
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        # Detect chapter headings: "1. 标题" or "一、标题" or "第一章 标题"
        if re.match(r'^[\d一二三四五六七八九十]+[\.\、\s]', stripped) and len(stripped) < 60:
            if current:
                chapters.append((current_title, '\n'.join(current)))
            current_title = stripped
            current = [stripped]
        else:
            current.append(stripped)
    
    if current:
        chapters.append((current_title, '\n'.join(current)))
    
    return chapters

# Find DOCX files
for name in ['药康宝典-1', '药康宝典-2']:
    found = False
    for prefix in ['/root/.openclaw/workspace/downloads', '/root/.openclaw/workspace/.kimi/downloads']:
        files = glob.glob(f'{prefix}/*{name}*.docx')
        if files:
            print(f"\n=== Extracting {name} from {files[0]} ===")
            text = extract_docx_text(files[0])
            
            # For 药康宝典, the first page is a table of contents, skip to first chapter
            # Find first occurrence of "经典化学合成反应标准操作"
            idx = text.find('经典化学合成反应标准操作')
            if idx > 0:
                text = text[idx:]
            
            chapters = split_by_headings(text)
            print(f"  Found {len(chapters)} chapters")
            
            for title, content in chapters[:20]:  # Limit to avoid spam
                # Sanitize title for filename
                safe = re.sub(r'[^\w\u4e00-\u9fff]', '_', title[:40]).strip('_')
                if not safe or len(safe) < 3:
                    continue
                filepath = os.path.join(OUT_DIR, f"{safe}.md")
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(f"# {title}\n\n")
                    f.write(f"> Source: {name}\n\n")
                    f.write(content)
                print(f"  Saved: {safe}.md ({len(content)} chars)")
            
            found = True
            break
    
    if not found:
        print(f"  {name}: NOT FOUND")

print("\nDone. Check", OUT_DIR)
