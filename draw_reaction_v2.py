#!/usr/bin/env python3
"""Draw professional reaction scheme with aligned structures + info table."""

from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image, ImageDraw, ImageFont
import os

rdDepictor.SetPreferCoordGen(True)
OUT = "/root/.openclaw/workspace/reaction"
os.makedirs(OUT, exist_ok=True)

# Font setup
FONT_CN_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_CN_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_EN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def load_font(size, bold=False):
    try:
        if bold:
            return ImageFont.truetype(FONT_CN_BOLD, size)
        return ImageFont.truetype(FONT_CN_REG, size)
    except:
        try:
            return ImageFont.truetype(FONT_EN, size)
        except:
            return ImageFont.load_default()

font_title = load_font(26, True)
font_label = load_font(20)
font_cond = load_font(18)
font_table_head = load_font(18, True)
font_table_cell = load_font(16)
font_small = load_font(14)

def draw_mol_png(smiles, width=500, height=350):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(width, height)
    opts = drawer.drawOptions()
    opts.padding = 0.12
    opts.atomLabelFontSize = 16
    opts.bondLineWidth = 3
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    return Image.open(BytesIO(drawer.GetDrawingText()))

from io import BytesIO

# --- SMILES ---
smiles_sub1 = "OCCCO"  # 1,3-propanediol
smiles_sub2 = "CC1=CC=C(S(=O)(Cl)=O)C=C1"  # p-toluenesulfonyl chloride
smiles_prod = "O=S(OCCCOS(=O)(C1=CC=C(C)C=C1)=O)(C2=CC=C(C)C=C2)=O"

# --- Render molecules ---
img_sub1 = draw_mol_png(smiles_sub1, 420, 280)
img_sub2 = draw_mol_png(smiles_sub2, 420, 280)
img_prod = draw_mol_png(smiles_prod, 600, 320)

# --- Layout constants ---
MARGIN = 40
IMG_TOP = 80
LABEL_TOP = 20
TABLE_TOP = 450
COL_PAD = 30

# Calculate widths
sub1_w = img_sub1.width
sub2_w = img_sub2.width
prod_w = img_prod.width

# Arrow width = enough for conditions (Et3N 2.5 eq + DCM)
arrow_w = 220
plus_w = 60

# Total width for reaction row
reaction_w = MARGIN + sub1_w + plus_w + sub2_w + arrow_w + prod_w + MARGIN + 80
reaction_h = 420

# Determine max height for vertical centering of images
max_img_h = max(img_sub1.height, img_sub2.height, img_prod.height)
img_center_y = IMG_TOP + max_img_h // 2

# Create canvas
canvas = Image.new("RGB", (reaction_w, 780), "white")
draw = ImageDraw.Draw(canvas)

# --- Title ---
title_text = "1,3-丙二醇二对甲苯磺酰化反应"
draw.text((MARGIN, 15), title_text, fill="black", font=font_title)

# --- Reaction row: calculate x positions ---
x = MARGIN

# Substrate 1
sub1_x = x
sub1_img_y = img_center_y - img_sub1.height // 2
sub1_label = "底物1: 1,3-丙二醇 (1.0 eq)"
canvas.paste(img_sub1, (sub1_x, sub1_img_y))
# Label at bottom
label_bbox = draw.textbbox((0, 0), sub1_label, font=font_label)
label_w = label_bbox[2] - label_bbox[0]
draw.text((sub1_x + (sub1_w - label_w)//2, sub1_img_y + img_sub1.height + 10), sub1_label, fill="black", font=font_label)

x += sub1_w + plus_w

# Plus sign
plus_x = x - plus_w//2
plus_y = img_center_y - 10
draw.text((plus_x, plus_y), "+", fill="black", font=font_title)

# Substrate 2
sub2_x = x
sub2_img_y = img_center_y - img_sub2.height // 2
sub2_label = "底物2: 对甲苯磺酰氯 (2.4 eq)"
canvas.paste(img_sub2, (sub2_x, sub2_img_y))
label_bbox = draw.textbbox((0, 0), sub2_label, font=font_label)
label_w = label_bbox[2] - label_bbox[0]
draw.text((sub2_x + (sub2_w - label_w)//2, sub2_img_y + img_sub2.height + 10), sub2_label, fill="black", font=font_label)

x += sub2_w + COL_PAD

# Arrow
arrow_x = x
arrow_y = img_center_y - 5
# Draw arrow body
arrow_shaft_y = arrow_y
draw.line([(arrow_x, arrow_shaft_y), (arrow_x + arrow_w - 40, arrow_shaft_y)], fill="black", width=4)
# Arrowhead
head_pts = [(arrow_x + arrow_w - 40, arrow_shaft_y - 12),
            (arrow_x + arrow_w - 20, arrow_shaft_y),
            (arrow_x + arrow_w - 40, arrow_shaft_y + 12)]
draw.polygon(head_pts, fill="black")
# Conditions centered above arrow
cond1 = "Et3N (2.5 eq)"
cond2 = "DCM"
cb1 = draw.textbbox((0, 0), cond1, font=font_cond)
cb2 = draw.textbbox((0, 0), cond2, font=font_cond)
c1w = cb1[2] - cb1[0]
c2w = cb2[2] - cb2[0]
arrow_mid = arrow_x + arrow_w // 2 - 20
draw.text((arrow_mid - c1w//2, arrow_shaft_y - 40), cond1, fill="black", font=font_cond)
draw.text((arrow_mid - c2w//2, arrow_shaft_y + 18), cond2, fill="black", font=font_cond)

x += arrow_w + COL_PAD

# Product
prod_x = x
prod_img_y = img_center_y - img_prod.height // 2
prod_label = "产物: 1,3-丙二醇二对甲苯磺酸酯"
canvas.paste(img_prod, (prod_x, prod_img_y))
label_bbox = draw.textbbox((0, 0), prod_label, font=font_label)
label_w = label_bbox[2] - label_bbox[0]
draw.text((prod_x + (prod_w - label_w)//2, prod_img_y + img_prod.height + 10), prod_label, fill="black", font=font_label)

# --- Table below ---
table_y = TABLE_TOP + 40
# Table columns: 化合物 | 分子式 | 分子量 | CAS号 | 当量 | 投料量 | 备注
cols = ["化合物", "分子式", "分子量", "CAS号", "当量", "投料量(g)", "备注"]
rows = [
    ["1,3-丙二醇", "C3H8O2", "76.09", "504-63-2", "1.0", "—", "溶剂DCM"],
    ["对甲苯磺酰氯", "C7H7ClO2S", "190.65", "98-59-9", "2.4", "—", "过量"],
    ["三乙胺", "C6H15N", "101.19", "121-44-8", "2.5", "—", "缚酸剂"],
    ["DCM", "CH2Cl2", "84.93", "75-09-2", "溶剂", "—", "干燥处理"],
    ["产物", "C17H20O6S2", "384.46", "—", "—", "—", "纯化后收率"],
]

# Column widths
col_widths = [180, 100, 90, 130, 70, 110, 130]
table_x = MARGIN
row_h = 36
header_h = 40

# Draw table header background
draw.rectangle([table_x, table_y, table_x + sum(col_widths), table_y + header_h], fill="#f0f0f0", outline="black", width=1)

# Header text
px = table_x
for i, col in enumerate(cols):
    cb = draw.textbbox((0, 0), col, font=font_table_head)
    tw = cb[2] - cb[0]
    th = cb[3] - cb[1]
    draw.text((px + (col_widths[i] - tw)//2, table_y + (header_h - th)//2), col, fill="black", font=font_table_head)
    px += col_widths[i]

# Draw rows
for ri, row in enumerate(rows):
    ry = table_y + header_h + ri * row_h
    # Alternating background
    if ri % 2 == 1:
        draw.rectangle([table_x, ry, table_x + sum(col_widths), ry + row_h], fill="#fafafa", outline=None, width=0)
    # Border
    draw.rectangle([table_x, ry, table_x + sum(col_widths), ry + row_h], outline="black", width=1)
    px = table_x
    for ci, cell in enumerate(row):
        cb = draw.textbbox((0, 0), cell, font=font_table_cell)
        tw = cb[2] - cb[0]
        th = cb[3] - cb[1]
        draw.text((px + (col_widths[ci] - tw)//2, ry + (row_h - th)//2), cell, fill="black", font=font_table_cell)
        px += col_widths[ci]

# Outer border
draw.rectangle([table_x, table_y, table_x + sum(col_widths), table_y + header_h + len(rows) * row_h], outline="black", width=2)

# Save
scheme_path = os.path.join(OUT, "reaction_v2.png")
canvas.save(scheme_path)
print(f"Saved: {scheme_path}")
