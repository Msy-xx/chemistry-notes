#!/usr/bin/env python3
"""Extract WuXi SOP chapters by TOP-LEVEL headings only (not subsections)."""

import zipfile
from xml.etree import ElementTree as ET
import glob, os, re

OUT_DIR = "/root/.openclaw/workspace/memory/药明康德SOP"

# Top-level chapter titles in 药康宝典 (from table of contents)
TOP_TITLES_1 = [
    "氨基的保护及脱保护策略",
    "胺的合成",
    "其他方法合成胺",
    "芳胺化反应",
    "酰胺及酰亚胺的合成",
    "腈的合成",
    "氰基转化为酯和酰胺",
    "酯交换为酰胺",
    "芳酰胺化反应",
    "氨基酸及其衍生物",
    "Mitsunobu 反应",
    "酯类化合物的合成",
    "Heck 反应",
    "Suzuki 反应",
    "钯催化的插羰反应",
    "Sandmeyer反应",
    "磺酰氯合成法",
]

TOP_TITLES_2 = [
    "醇的制备",
    "羟基的保护",
    "甲基芳基醚去甲基化反应",
    "脱羟基反应",
    "醛酮的合成",
    "酮还原成亚甲基",
    "α-卤代酮的合成",
    "脂肪卤代物的合成",
    "杂环的酚羟基或醚的烷氧基卤代反应",
    "有机氟化合物的合成",
    "羧酸的合成——水解法",
    "硝基化合物的合成",
    "脲与硫脲的合成",
    "吲哚的合成",
]

ALL_TOP = {t: True for t in TOP_TITLES_1 + TOP_TITLES_2}

def extract_docx(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read('word/document.xml')
    root = ET.fromstring(xml)
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    texts = []
    for p in root.findall('.//w:p', ns):
        para = ''.join(t.text for t in p.findall('.//w:t', ns) if t.text)
        if para.strip():
            texts.append(para.strip())
    return texts

def split_by_top_titles(lines):
    """Split lines into top-level chapters."""
    chapters = {}
    current_title = None
    current = []
    
    for line in lines:
        # Check if this line starts a top-level chapter
        matched = None
        for title in ALL_TOP:
            if line.startswith(title) or line.replace(' ', '').startswith(title.replace(' ', '')):
                matched = title
                break
        
        if matched:
            if current_title and current:
                chapters[current_title] = '\n'.join(current)
            current_title = matched
            current = [line]
        elif current_title:
            current.append(line)
    
    if current_title and current:
        chapters[current_title] = '\n'.join(current)
    
    return chapters

# Process both files
for name, top_titles in [('药康宝典-1', TOP_TITLES_1), ('药康宝典-2', TOP_TITLES_2)]:
    found = False
    for prefix in ['/root/.openclaw/workspace/downloads', '/root/.openclaw/workspace/.kimi/downloads']:
        files = glob.glob(f'{prefix}/*{name}*.docx')
        if files:
            print(f"\n=== {name} ===")
            lines = extract_docx(files[0])
            chapters = split_by_top_titles(lines)
            print(f"  Found {len(chapters)} top-level chapters")
            
            for title, content in chapters.items():
                safe = re.sub(r'[^\w\u4e00-\u9fff]', '_', title[:40]).strip('_').replace('__', '_')
                filepath = os.path.join(OUT_DIR, f"{safe}.md")
                
                # Skip if already exists and has content
                if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:
                    print(f"  SKIP (exists): {safe}.md")
                    continue
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(f"# {title}\n\n")
                    f.write(f"> Source: {name}\n\n")
                    f.write(content)
                print(f"  EXTRACTED: {safe}.md ({len(content)} chars)")
            
            found = True
            break
    
    if not found:
        print(f"  {name}: NOT FOUND")

print("\nDone. Check", OUT_DIR)
