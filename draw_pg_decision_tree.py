#!/usr/bin/env python3
"""Generate a visual decision tree for protecting group selection."""

from PIL import Image, ImageDraw, ImageFont
import os

# Canvas setup
W, H = 2400, 1600
img = Image.new('RGB', (W, H), 'white')
draw = ImageDraw.Draw(img)

# Fonts
try:
    title_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 36)
    header_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 28)
    body_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 22)
    small_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 18)
    mono_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
except:
    title_font = ImageFont.load_default()
    header_font = body_font = small_font = mono_font = title_font

# Colors
C_HEADER = "#2c3e50"
C_NODE = "#3498db"
C_NODE2 = "#e74c3c"
C_NODE3 = "#2ecc71"
C_NODE4 = "#9b59b6"
C_LINE = "#7f8c8d"
C_TEXT = "#2c3e50"
C_HIGHLIGHT = "#f39c12"

def draw_rounded_rect(draw, xy, fill, outline=None, width=2, radius=10):
    x1, y1, x2, y2 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_text_centered(draw, text, x, y, font, fill=C_TEXT):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text((x - tw//2, y - th//2), text, font=font, fill=fill)

def draw_box(draw, x, y, w, h, text, font, fill="white", outline=C_NODE, text_color=C_TEXT):
    draw_rounded_rect(draw, [x-w//2, y-h//2, x+w//2, y+h//2], fill=fill, outline=outline, width=2)
    draw_text_centered(draw, text, x, y, font, text_color)

# Title
draw.text((W//2 - 400, 30), "氨基保护基选择决策树", font=title_font, fill=C_HEADER)
draw.text((W//2 - 350, 75), "Protecting Group Selection Decision Tree for Amines", font=mono_font, fill=C_LINE)

# Level 0: Start
draw_box(draw, W//2, 140, 280, 50, "需要保护的官能团？", header_font, fill="#ecf0f1", outline=C_HEADER)

# Level 1: Branch by functional group
# Left branch: 氨基
draw.line([(W//2, 165), (W//2, 200)], fill=C_LINE, width=2)
draw.line([(W//2, 200), (400, 200)], fill=C_LINE, width=2)
draw.line([(400, 200), (400, 230)], fill=C_LINE, width=2)
draw_box(draw, 400, 255, 180, 50, "氨基 (-NH₂)", header_font, fill="#e8f6f3", outline=C_NODE3)

# Right branch: 羟基  
draw.line([(W//2, 200), (W-400, 200)], fill=C_LINE, width=2)
draw.line([(W-400, 200), (W-400, 230)], fill=C_LINE, width=2)
draw_box(draw, W-400, 255, 180, 50, "羟基 (-OH)", header_font, fill="#fef9e7", outline=C_HIGHLIGHT)

# Level 2: For amines - what type?
draw.line([(400, 280), (400, 310)], fill=C_LINE, width=2)
draw.line([(400, 310), (200, 310)], fill=C_LINE, width=2)
draw.line([(200, 310), (200, 340)], fill=C_LINE, width=2)
draw_box(draw, 200, 365, 160, 45, "伯胺 (1°)", body_font, fill="white", outline=C_NODE)

draw.line([(400, 310), (600, 310)], fill=C_LINE, width=2)
draw.line([(600, 310), (600, 340)], fill=C_LINE, width=2)
draw_box(draw, 600, 365, 160, 45, "仲胺 (2°)", body_font, fill="white", outline=C_NODE)

# Level 3: For primary amines - reaction conditions ahead?
draw.line([(200, 388), (200, 420)], fill=C_LINE, width=2)
draw.line([(200, 420), (100, 420)], fill=C_LINE, width=2)
draw.line([(100, 420), (100, 450)], fill=C_LINE, width=2)
draw_box(draw, 100, 475, 140, 40, "酸性条件", body_font, fill="#fdebd0", outline=C_NODE2)

draw.line([(200, 420), (300, 420)], fill=C_LINE, width=2)
draw.line([(300, 420), (300, 450)], fill=C_LINE, width=2)
draw_box(draw, 300, 475, 140, 40, "碱性条件", body_font, fill="#d5f5e3", outline=C_NODE3)

# Level 4: Recommendations for acidic conditions
draw.line([(100, 495), (100, 530)], fill=C_LINE, width=2)
draw.line([(100, 530), (60, 530)], fill=C_LINE, width=2)
draw.line([(60, 530), (60, 560)], fill=C_LINE, width=2)
draw_box(draw, 60, 585, 100, 70, "Cbz\nFmoc\nAlloc", small_font, fill="white", outline=C_NODE)

draw.line([(100, 530), (140, 530)], fill=C_LINE, width=2)
draw.line([(140, 530), (140, 560)], fill=C_LINE, width=2)
draw_box(draw, 140, 585, 100, 70, "Boc\nTfa\n(需脱除)\n", small_font, fill="#fadbd8", outline=C_NODE2)

# Level 4: Recommendations for basic conditions
draw.line([(300, 495), (300, 530)], fill=C_LINE, width=2)
draw.line([(300, 530), (260, 530)], fill=C_LINE, width=2)
draw.line([(260, 530), (260, 560)], fill=C_LINE, width=2)
draw_box(draw, 260, 585, 100, 70, "Cbz\nBn\nPMB", small_font, fill="white", outline=C_NODE)

draw.line([(300, 530), (340, 530)], fill=C_LINE, width=2)
draw.line([(340, 530), (340, 560)], fill=C_LINE, width=2)
draw_box(draw, 340, 585, 100, 70, "Boc\nFmoc\nTos", small_font, fill="white", outline=C_NODE)

# For secondary amines - similar branching
draw.line([(600, 388), (600, 420)], fill=C_LINE, width=2)
draw.line([(600, 420), (500, 420)], fill=C_LINE, width=2)
draw.line([(500, 420), (500, 450)], fill=C_LINE, width=2)
draw_box(draw, 500, 475, 140, 40, "酸性条件", body_font, fill="#fdebd0", outline=C_NODE2)

draw.line([(600, 420), (700, 420)], fill=C_LINE, width=2)
draw.line([(700, 420), (700, 450)], fill=C_LINE, width=2)
draw_box(draw, 700, 475, 140, 40, "碱性条件", body_font, fill="#d5f5e3", outline=C_NODE3)

# Secondary - acidic
draw.line([(500, 495), (500, 530)], fill=C_LINE, width=2)
draw_box(draw, 500, 560, 120, 50, "Cbz\nFmoc", small_font, fill="white", outline=C_NODE)

# Secondary - basic
draw.line([(700, 495), (700, 530)], fill=C_LINE, width=2)
draw_box(draw, 700, 560, 120, 50, "Boc\nTos", small_font, fill="white", outline=C_NODE)

# ===== HYDROGENATION CHECK =====
draw.line([(100, 620), (100, 650)], fill=C_LINE, width=2)
draw.line([(100, 650), (60, 650)], fill=C_LINE, width=2)
draw.line([(60, 650), (60, 680)], fill=C_LINE, width=2)
draw_box(draw, 60, 705, 100, 45, "需氢化？", small_font, fill="#fadbd8", outline=C_NODE2)

draw.line([(100, 650), (140, 650)], fill=C_LINE, width=2)
draw.line([(140, 650), (140, 680)], fill=C_LINE, width=2)
draw_box(draw, 140, 705, 100, 45, "不氢化？", small_font, fill="#d5f5e3", outline=C_NODE3)

# Hydrogenation: avoid Cbz, Bn
draw.line([(60, 728), (60, 760)], fill=C_LINE, width=2)
draw_box(draw, 60, 785, 110, 55, "→ 选Boc\n或Fmoc\n(耐氢化)", small_font, fill="#fadbd8", outline=C_NODE2)

# No hydrogenation: Cbz/Bn fine
draw.line([(140, 728), (140, 760)], fill=C_LINE, width=2)
draw_box(draw, 140, 785, 110, 55, "→ Cbz/Bn\n可氢解脱除", small_font, fill="#d5f5e3", outline=C_NODE3)

# ===== ORTHOGONAL PROTECTION =====
draw.line([(200, 365), (200, 400)], fill=C_LINE, width=2)  # Already have line
draw.line([(200, 400), (400, 400)], fill=C_LINE, width=2)
draw.line([(400, 400), (400, 800)], fill=C_LINE, width=2)
draw.line([(400, 800), (350, 800)], fill=C_LINE, width=2)
draw.line([(350, 800), (350, 830)], fill=C_LINE, width=2)
draw_box(draw, 350, 855, 140, 45, "正交保护？", header_font, fill="#e8daef", outline=C_NODE4)

# Orthogonal examples
draw.line([(350, 878), (350, 910)], fill=C_LINE, width=2)
draw.line([(350, 910), (280, 910)], fill=C_LINE, width=2)
draw_line_to_box = draw.line([(280, 910), (280, 940)], fill=C_LINE, width=2)
draw_box(draw, 280, 965, 160, 70, "Cbz + Boc\n(氢解 vs 酸解)", small_font, fill="white", outline=C_NODE4)

draw.line([(350, 910), (420, 910)], fill=C_LINE, width=2)
draw.line([(420, 910), (420, 940)], fill=C_LINE, width=2)
draw_box(draw, 420, 965, 160, 70, "Fmoc + Boc\n(碱解 vs 酸解)", small_font, fill="white", outline=C_NODE4)

# ===== HYDROXYL BRANCH (Right side) =====
draw.line([(W-400, 280), (W-400, 310)], fill=C_LINE, width=2)
draw.line([(W-400, 310), (W-600, 310)], fill=C_LINE, width=2)
draw.line([(W-600, 310), (W-600, 340)], fill=C_LINE, width=2)
draw_box(draw, W-600, 365, 160, 45, "伯醇 (1°)", body_font, fill="white", outline=C_NODE)

draw.line([(W-400, 310), (W-200, 310)], fill=C_LINE, width=2)
draw.line([(W-200, 310), (W-200, 340)], fill=C_LINE, width=2)
draw_box(draw, W-200, 365, 160, 45, "仲/叔醇", body_font, fill="white", outline=C_NODE)

# Primary alcohol - conditions
draw.line([(W-600, 388), (W-600, 420)], fill=C_LINE, width=2)
draw.line([(W-600, 420), (W-700, 420)], fill=C_LINE, width=2)
draw.line([(W-700, 420), (W-700, 450)], fill=C_LINE, width=2)
draw_box(draw, W-700, 475, 140, 40, "酸性条件", body_font, fill="#fdebd0", outline=C_NODE2)

draw.line([(W-600, 420), (W-500, 420)], fill=C_LINE, width=2)
draw.line([(W-500, 420), (W-500, 450)], fill=C_LINE, width=2)
draw_box(draw, W-500, 475, 140, 40, "碱性条件", body_font, fill="#d5f5e3", outline=C_NODE3)

# Primary - acidic: TBDMS/TBDPS
draw.line([(W-700, 495), (W-700, 530)], fill=C_LINE, width=2)
draw_box(draw, W-700, 560, 130, 50, "TBDMS\nTBDPS\n(耐酸)", small_font, fill="white", outline=C_NODE)

# Primary - basic: Bn/PMB
draw.line([(W-500, 495), (W-500, 530)], fill=C_LINE, width=2)
draw_box(draw, W-500, 560, 130, 50, "Bn\nPMB\n(耐碱)", small_font, fill="white", outline=C_NODE)

# Secondary/tertiary - TBDPS preferred
draw.line([(W-200, 388), (W-200, 420)], fill=C_LINE, width=2)
draw_box(draw, W-200, 470, 180, 50, "→ TBDPS\n(位阻大，稳定)", body_font, fill="white", outline=C_NODE)

# ===== SUMMARY TABLE AT BOTTOM =====
table_y = 1080
draw.text((80, table_y), "氨基保护基稳定性速查", font=header_font, fill=C_HEADER)

# Table header
headers = ["保护基", "导入条件", "酸解", "碱解", "氢解", "其它脱除"]
col_x = [80, 250, 480, 650, 820, 990]
col_w = [150, 200, 150, 150, 150, 200]

for i, h in enumerate(headers):
    draw.rectangle([col_x[i], table_y+40, col_x[i]+col_w[i], table_y+75], fill="#34495e")
    draw.text((col_x[i]+10, table_y+45), h, font=small_font, fill="white")

# Table data
pg_data = [
    ["Cbz", "Cbz-Cl/Na₂CO₃", "稳定", "稳定", "Pd-C/H₂", "HBr/HOAc; TMSI"],
    ["Boc", "Boc₂O/NaOH", "TFA/HCl", "稳定", "稳定", "Me₃SiI"],
    ["Fmoc", "Fmoc-Cl/NaHCO₃", "稳定", "哌啶/DMF", "稳定", "稳定"],
    ["Alloc", "Alloc-Cl/Py", "稳定", "稳定", "稳定", "Pd(0)/Bu₃SnH"],
    ["Teoc", "Teoc-Cl/碱", "稳定", "稳定", "稳定", "TBAF"],
    ["Tos", "Tos-Cl/Py", "稳定", "Na/萘", "稳定", "HBr/HOAc"],
    ["Bn", "Bn-Br/NaH", "稳定", "稳定", "Pd-C/H₂", "Na/NH₃(液)"],
    ["PMB", "PMB-Br/NaH", "稳定", "稳定", "Pd-C/H₂", "DDQ; CAN"],
]

for row_idx, row in enumerate(pg_data):
    y = table_y + 75 + row_idx * 35
    bg = "#ecf0f1" if row_idx % 2 == 0 else "white"
    for col_idx, cell in enumerate(row):
        draw.rectangle([col_x[col_idx], y, col_x[col_idx]+col_w[col_idx], y+35], fill=bg, outline="#bdc3c7")
        draw.text((col_x[col_idx]+10, y+5), cell, font=small_font, fill=C_TEXT)

# Legend
draw.text((80, table_y + 400), "图例：", font=body_font, fill=C_HEADER)
draw.rectangle([150, table_y+405, 200, table_y+425], fill="#fdebd0", outline=C_NODE2)
draw.text((210, table_y+403), "酸性条件脱除/不稳定", font=small_font, fill=C_TEXT)
draw.rectangle([450, table_y+405, 500, table_y+425], fill="#d5f5e3", outline=C_NODE3)
draw.text((510, table_y+403), "碱性条件脱除/稳定", font=small_font, fill=C_TEXT)
draw.rectangle([750, table_y+405, 800, table_y+425], fill="#e8daef", outline=C_NODE4)
draw.text((810, table_y+403), "正交保护组合", font=small_font, fill=C_TEXT)

# Save
os.makedirs("/root/.openclaw/workspace/reaction", exist_ok=True)
img.save("/root/.openclaw/workspace/reaction/protecting_group_decision_tree.png")
print("Saved: protecting_group_decision_tree.png")
