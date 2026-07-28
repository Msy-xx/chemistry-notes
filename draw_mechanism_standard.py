#!/usr/bin/env python3
"""Generate a reaction mechanism diagram following the user's standard.
Standard: Curved arrows from electron source (lone pair or bond) to acceptor atom,
          intermediates labeled with charge, stepwise arrows separating stages,
          byproducts shown explicitly.
"""

from PIL import Image, ImageDraw, ImageFont
from rdkit import Chem
from rdkit.Chem import Draw, AllChem
import os

# Canvas
W, H = 2400, 1200
img = Image.new('RGB', (W, H), 'white')
draw = ImageDraw.Draw(img)

# Fonts
try:
    title_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 32)
    label_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 22)
    small_font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 18)
    arrow_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
except:
    title_font = label_font = small_font = arrow_font = ImageFont.load_default()

C_BLACK = "#2c3e50"
C_RED = "#e74c3c"
C_BLUE = "#3498db"
C_GRAY = "#7f8c8d"

def draw_arrow(draw, start, end, color=C_BLACK, width=2, head_len=10):
    """Draw an arrow with a filled head."""
    draw.line([start, end], fill=color, width=width)
    # Arrow head
    dx = end[0] - start[0]
    dy = end[1] - start[1]
    angle = math.atan2(dy, dx)
    # Left wing
    x1 = end[0] - head_len * math.cos(angle - 0.5)
    y1 = end[1] - head_len * math.sin(angle - 0.5)
    # Right wing
    x2 = end[0] - head_len * math.cos(angle + 0.5)
    y2 = end[1] - head_len * math.sin(angle + 0.5)
    draw.polygon([end, (x1, y1), (x2, y2)], fill=color)

def draw_curved_arrow(draw, start, control, end, color=C_BLUE, width=2):
    """Draw a curved arrow (quadratic Bezier approximation)."""
    points = []
    for t in range(0, 101, 2):
        t = t / 100
        x = (1-t)**2 * start[0] + 2*(1-t)*t * control[0] + t**2 * end[0]
        y = (1-t)**2 * start[1] + 2*(1-t)*t * control[1] + t**2 * end[1]
        points.append((x, y))
    for i in range(len(points)-1):
        draw.line([points[i], points[i+1]], fill=color, width=width)
    # Arrow head at end
    draw.polygon([end, (end[0]-6, end[1]-10), (end[0]+6, end[1]-10)], fill=color)

import math

# Title
draw.text((50, 30), "PBr₃与羧酸反应机理", font=title_font, fill=C_BLACK)
draw.text((50, 70), "Mechanism: PBr₃ + RCOOH → RCOBr + HOPBr₂", font=label_font, fill=C_GRAY)

# Step 1: Reactants
# PBr3 structure (left)
pbr3_x, pbr3_y = 200, 250
draw.text((pbr3_x-30, pbr3_y-80), "Step 1", font=label_font, fill=C_BLACK)
# P center
draw.ellipse([pbr3_x-10, pbr3_y-10, pbr3_x+10, pbr3_y+10], fill="orange", outline=C_BLACK, width=2)
draw.text((pbr3_x-5, pbr3_y-5), "P", font=label_font, fill="white")
# Br bonds
draw.line([pbr3_x, pbr3_y-10, pbr3_x-25, pbr3_y-40], fill=C_BLACK, width=2)
draw.text((pbr3_x-35, pbr3_y-55), "Br", font=label_font, fill=C_BLACK)
draw.line([pbr3_x-7, pbr3_y+7, pbr3_x-30, pbr3_y+35], fill=C_BLACK, width=2)
draw.text((pbr3_x-45, pbr3_y+30), "Br", font=label_font, fill=C_BLACK)
draw.line([pbr3_x+7, pbr3_y+7, pbr3_x+30, pbr3_y+35], fill=C_BLACK, width=2)
draw.text((pbr3_x+30, pbr3_y+30), "Br", font=label_font, fill=C_BLACK)

# Carboxylic acid (right)
cooh_x, cooh_y = 450, 250
draw.line([(cooh_x-40, cooh_y), (cooh_x, cooh_y)], fill=C_BLACK, width=2)  # R-C
draw.text((cooh_x-60, cooh_y-10), "R", font=label_font, fill=C_BLACK)
draw.line([(cooh_x, cooh_y), (cooh_x+30, cooh_y-25)], fill=C_BLACK, width=2)  # C=O
draw.text((cooh_x+30, cooh_y-40), "O", font=label_font, fill=C_BLACK)
draw.line([(cooh_x, cooh_y), (cooh_x+30, cooh_y+25)], fill=C_BLACK, width=2)  # C-O
draw.line([(cooh_x+30, cooh_y+25), (cooh_x+55, cooh_y+25)], fill=C_BLACK, width=2)  # O-H
draw.text((cooh_x+55, cooh_y+15), "H", font=label_font, fill=C_BLACK)
draw.text((cooh_x+20, cooh_y+30), "O", font=label_font, fill=C_BLACK)

# Lone pair on OH oxygen
draw.ellipse([cooh_x+22, cooh_y+8, cooh_x+28, cooh_y+14], fill=C_BLUE, outline=C_BLUE)
draw.ellipse([cooh_x+32, cooh_y+8, cooh_x+38, cooh_y+14], fill=C_BLUE, outline=C_BLUE)

# Curved arrow 1: O lone pair attacks P
draw_curved_arrow(draw, (cooh_x+30, cooh_y+10), (cooh_x+80, cooh_y-50), (pbr3_x+10, pbr3_y-5), color=C_BLUE, width=2)

# Curved arrow 2: P-Br bond breaks, electrons to Br
draw_curved_arrow(draw, (pbr3_x-15, pbr3_y-25), (pbr3_x-50, pbr3_y-80), (pbr3_x-50, pbr3_y-120), color=C_RED, width=2)

# Step arrow
step_x = 600
draw.line([(step_x, 200), (step_x, 350)], fill=C_GRAY, width=2)
draw.polygon([(step_x, 350), (step_x-8, 340), (step_x+8, 340)], fill=C_GRAY)

# Step 2: Intermediate + Br- attack
int_x, int_y = 800, 250
draw.text((int_x-50, int_y-80), "Step 2: 中间体", font=label_font, fill=C_BLACK)
# R-C(=O)O-PBr2+
# R-C
draw.line([(int_x-40, int_y), (int_x, int_y)], fill=C_BLACK, width=2)
draw.text((int_x-60, int_y-10), "R", font=label_font, fill=C_BLACK)
# C=O
draw.line([(int_x, int_y), (int_x+30, int_y-25)], fill=C_BLACK, width=2)
draw.text((int_x+30, int_y-40), "O", font=label_font, fill=C_BLACK)
# C-O
draw.line([(int_x, int_y), (int_x+30, int_y+25)], fill=C_BLACK, width=2)
# O-P
draw.line([(int_x+30, int_y+25), (int_x+70, int_y+25)], fill=C_BLACK, width=2)
# P center
draw.ellipse([int_x+65, int_y+15, int_x+85, int_y+35], fill="orange", outline=C_BLACK, width=2)
draw.text((int_x+70, int_y+18), "P", font=small_font, fill="white")
# P-Br bonds
draw.line([(int_x+75, int_y+25), (int_x+95, int_y+5)], fill=C_BLACK, width=2)
draw.text((int_x+95, int_y-5), "Br", font=label_font, fill=C_BLACK)
draw.line([(int_x+75, int_y+25), (int_x+95, int_y+45)], fill=C_BLACK, width=2)
draw.text((int_x+95, int_y+40), "Br", font=label_font, fill=C_BLACK)
# O-H
draw.line([(int_x+30, int_y+25), (int_x+30, int_y+55)], fill=C_BLACK, width=2)
draw.text((int_x+25, int_y+60), "H", font=label_font, fill=C_BLACK)
# + charge on P
draw.text((int_x+88, int_y+15), "+", font=label_font, fill=C_RED)

# Br- (nucleophile)
br_x, br_y = int_x+130, int_y+30
draw.text((br_x, br_y), "Br⁻", font=label_font, fill=C_BLACK)

# Curved arrow 3: Br- attacks C=O carbon
draw_curved_arrow(draw, (br_x-10, br_y+5), (int_x+100, int_y+60), (int_x+10, int_y+10), color=C_BLUE, width=2)

# Curved arrow 4: C-O bond breaks, electrons to O
draw_curved_arrow(draw, (int_x+15, int_y+5), (int_x-30, int_y-50), (int_x-30, int_y-80), color=C_RED, width=2)

# Step arrow
step2_x = int_x + 200
draw.line([(step2_x, 200), (step2_x, 350)], fill=C_GRAY, width=2)
draw.polygon([(step2_x, 350), (step2_x-8, 340), (step2_x+8, 340)], fill=C_GRAY)

# Step 3: Products
prod_x, prod_y = step2_x + 150, 250
draw.text((prod_x-50, prod_y-80), "Step 3: 产物", font=label_font, fill=C_BLACK)

# Acyl bromide: R-COBr
draw.line([(prod_x-40, prod_y), (prod_x, prod_y)], fill=C_BLACK, width=2)
draw.text((prod_x-60, prod_y-10), "R", font=label_font, fill=C_BLACK)
draw.line([(prod_x, prod_y), (prod_x+30, prod_y-25)], fill=C_BLACK, width=2)
draw.text((prod_x+30, prod_y-40), "O", font=label_font, fill=C_BLACK)
draw.line([(prod_x, prod_y), (prod_x+30, prod_y+25)], fill=C_BLACK, width=2)
draw.text((prod_x+30, prod_y+15), "Br", font=label_font, fill=C_BLACK)

# Byproduct: HOPBr2
draw.text((prod_x+100, prod_y-10), "+", font=label_font, fill=C_BLACK)
by_x, by_y = prod_x + 150, prod_y
# H-O-PBr2
draw.line([(by_x, by_y), (by_x+20, by_y)], fill=C_BLACK, width=2)  # H-O
draw.text((by_x-15, by_y-10), "H", font=label_font, fill=C_BLACK)
draw.text((by_x+10, by_y-10), "O", font=label_font, fill=C_BLACK)
draw.line([(by_x+25, by_y), (by_x+55, by_y)], fill=C_BLACK, width=2)  # O-P
draw.ellipse([by_x+50, by_y-10, by_x+70, by_y+10], fill="orange", outline=C_BLACK, width=2)
draw.text((by_x+55, by_y-7), "P", font=small_font, fill="white")
draw.line([(by_x+65, by_y), (by_x+85, by_y-20)], fill=C_BLACK, width=2)
draw.text((by_x+85, by_y-30), "Br", font=label_font, fill=C_BLACK)
draw.line([(by_x+65, by_y), (by_x+85, by_y+20)], fill=C_BLACK, width=2)
draw.text((by_x+85, by_y+15), "Br", font=label_font, fill=C_BLACK)

# Legend
draw.text((50, 450), "图例：", font=label_font, fill=C_BLACK)
draw.ellipse([120, 455, 130, 465], fill=C_BLUE, outline=C_BLUE)
draw.ellipse([135, 455, 145, 465], fill=C_BLUE, outline=C_BLUE)
draw.text((155, 450), "孤对电子", font=small_font, fill=C_BLACK)

draw.line([(300, 460), (340, 460)], fill=C_BLUE, width=2)
draw.polygon([(340, 460), (330, 450), (330, 470)], fill=C_BLUE)
draw.text((350, 450), "电子推动弯箭头", font=small_font, fill=C_BLACK)

draw.line([(550, 460), (590, 460)], fill=C_RED, width=2)
draw.polygon([(590, 460), (580, 450), (580, 470)], fill=C_RED)
draw.text((600, 450), "键断裂（电子流向）", font=small_font, fill=C_BLACK)

draw.text((50, 500), "反应类型：SN2型亲核取代 + 酰基转移", font=label_font, fill=C_BLACK)
draw.text((50, 530), "参考：药明康德SOP — 酰胺及酰亚胺的合成 — 酰氯制备", font=small_font, fill=C_GRAY)

# Save
os.makedirs("/root/.openclaw/workspace/reaction", exist_ok=True)
img.save("/root/.openclaw/workspace/reaction/mechanism_standard.png")
print("Saved: mechanism_standard.png")
