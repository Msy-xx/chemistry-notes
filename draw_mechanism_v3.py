#!/usr/bin/env python3
"""
Standard reaction mechanism diagram following textbook conventions.
References: Clayden Organic Chemistry, 史上最全最优有机反应机理总结
"""

from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import os, math

rdDepictor.SetPreferCoordGen(True)
OUT = "/root/.openclaw/workspace/reaction"
os.makedirs(OUT, exist_ok=True)

FONT_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def load_font(size, bold=False):
    try:
        if bold:
            return ImageFont.truetype(FONT_B, size)
        return ImageFont.truetype(FONT_R, size)
    except:
        return ImageFont.load_default()

font_title = load_font(32, True)
font_section = load_font(22, True)
font_label = load_font(18)
font_sub = load_font(14)
font_ts = load_font(16, True)
font_energy = load_font(12)
font_ref = load_font(11)

def draw_mol(smiles, w, h):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(w, h)
    opts = drawer.drawOptions()
    opts.padding = 0.08
    opts.atomLabelFontSize = 14
    opts.bondLineWidth = 3
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    return Image.open(BytesIO(drawer.GetDrawingText()))

def draw_curved_arrow(draw, start, end, ctrl, color="red", width=2, head_len=10):
    """Standard curved arrow for electron pushing."""
    points = []
    for t in range(0, 101, 2):
        t /= 100.0
        x = (1-t)**2 * start[0] + 2*(1-t)*t * ctrl[0] + t**2 * end[0]
        y = (1-t)**2 * start[1] + 2*(1-t)*t * ctrl[1] + t**2 * end[1]
        points.append((x, y))
    for i in range(len(points)-1):
        draw.line([points[i], points[i+1]], fill=color, width=width)
    dx = end[0] - ctrl[0]
    dy = end[1] - ctrl[1]
    angle = math.atan2(dy, dx)
    a1 = angle + math.pi * 0.75
    a2 = angle - math.pi * 0.75
    h1 = (end[0] + head_len * math.cos(a1), end[1] + head_len * math.sin(a1))
    h2 = (end[0] + head_len * math.cos(a2), end[1] + head_len * math.sin(a2))
    draw.polygon([end, h1, h2], fill=color)

def draw_perpendicular_dashes(draw, p1, p2, color="gray", length=18, dash=4, width=2):
    """Draw perpendicular dashed line at bond midpoint (standard textbook convention)."""
    mx = (p1[0] + p2[0]) / 2
    my = (p1[1] + p2[1]) / 2
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dist = math.sqrt(dx*dx + dy*dy)
    if dist < 0.001:
        return
    perp_x = -dy / dist
    perp_y = dx / dist
    half = length / 2
    for i in range(0, int(half), dash * 2):
        s = i / half
        e = min((i + dash) / half, 1.0)
        x1a = mx + perp_x * half * s
        y1a = my + perp_y * half * s
        x1b = mx + perp_x * half * e
        y1b = my + perp_y * half * e
        draw.line([(x1a, y1a), (x1b, y1b)], fill=color, width=width)
        x2a = mx - perp_x * half * s
        y2a = my - perp_y * half * s
        x2b = mx - perp_x * half * e
        y2b = my - perp_y * half * e
        draw.line([(x2a, y2a), (x2b, y2b)], fill=color, width=width)

def draw_dashed_rect(draw, x1, y1, x2, y2, color, dash=8):
    w = x2 - x1
    h = y2 - y1
    for i in range(0, int(w), dash*2):
        draw.line([(x1 + i, y1), (min(x1 + i + dash, x2), y1)], fill=color, width=2)
    for i in range(0, int(w), dash*2):
        draw.line([(x1 + i, y2), (min(x1 + i + dash, x2), y2)], fill=color, width=2)
    for i in range(0, int(h), dash*2):
        draw.line([(x1, y1 + i), (x1, min(y1 + i + dash, y2))], fill=color, width=2)
    for i in range(0, int(h), dash*2):
        draw.line([(x2, y1 + i), (x2, min(y1 + i + dash, y2))], fill=color, width=2)

# ==================== MOLECULES ====================
mol_w, mol_h = 380, 240

img_diol = draw_mol("OCCCO", mol_w, mol_h)
img_tscl = draw_mol("CC1=CC=C(S(=O)(Cl)=O)C=C1", mol_w, mol_h)
img_ete3n = draw_mol("CCN(CC)CC", 180, 110)
img_int = draw_mol("O=S(=O)(c1ccc(C)cc1)OCCC[O-]", mol_w, mol_h)
img_prod = draw_mol("Cc1ccc(S(=O)(=O)OCCCOS(=O)(=O)c2ccc(C)cc2)cc1", mol_w + 100, mol_h + 50)

# ==================== CANVAS ====================
W = 2400
H = 1350
M = 40

canvas = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(canvas)

# Title with reference
draw.text((W//2 - 350, 12), "1,3-丙二醇二对甲苯磺酰化反应机理", fill="black", font=font_title)
draw.text((W//2 - 180, 48), "参考：Clayden Organic Chemistry, 史上最全最优有机反应机理总结", fill="gray", font=font_ref)

# === SECTION 1: Reaction Pathway ===
path_y = 80
path_h = 560

draw.text((M, path_y), "反应路径与电子推动 (标准箭头表示法)", fill="black", font=font_section)
draw.rectangle([M, path_y + 30, W - M, path_y + path_h], outline="#333", width=2)

img_top_y = path_y + 55

# --- Diol ---
diol_x = M + 40
diol_y = img_top_y + 20
canvas.paste(img_diol, (diol_x, diol_y))
# Draw lone pair dots on OH oxygens
# Left OH: O at ~x=50, y=140 relative to diol image
# Right OH: O at ~x=330, y=140 relative to diol image
# Draw lone pair dots: "o" or two dots near O atoms
left_o = (diol_x + 55, diol_y + 135)
right_o = (diol_x + 325, diol_y + 135)
draw.ellipse([left_o[0]-4, left_o[1]-4, left_o[0]+4, left_o[1]+4], fill="blue")
draw.ellipse([left_o[0]+8, left_o[1]-4, left_o[0]+16, left_o[1]+4], fill="blue")
draw.ellipse([right_o[0]-4, right_o[1]-4, right_o[0]+4, right_o[1]+4], fill="blue")
draw.ellipse([right_o[0]+8, right_o[1]-4, right_o[0]+16, right_o[1]+4], fill="blue")
draw.text((left_o[0]-10, left_o[1]-15), "..", fill="blue", font=font_label)
draw.text((right_o[0]-10, right_o[1]-15), "..", fill="blue", font=font_label)

draw.text((diol_x + 80, diol_y + mol_h + 15), "1,3-丙二醇", fill="black", font=font_label)

# --- Et3N (base) above ---
ete3n_x = diol_x + mol_w - 90
ete3n_y = diol_y - 55
canvas.paste(img_ete3n, (ete3n_x, ete3n_y))
draw.text((ete3n_x + 10, ete3n_y - 22), "Et3N (碱, 缚酸剂)", fill="#0066cc", font=font_sub)
# Draw lone pair on Et3N N
n_pos = (ete3n_x + 90, ete3n_y + 55)
draw.ellipse([n_pos[0]-3, n_pos[1]-3, n_pos[0]+3, n_pos[1]+3], fill="blue")
draw.ellipse([n_pos[0]+5, n_pos[1]-3, n_pos[0]+11, n_pos[1]+3], fill="blue")

# --- TsCl ---
tscl_x = diol_x + mol_w + 180
tscl_y = diol_y + 25
canvas.paste(img_tscl, (tscl_x, tscl_y))
# S atom position (approximate from structure)
s_pos = (tscl_x + 250, tscl_y + 85)
cl_pos = (tscl_x + 300, tscl_y + 85)
draw.text((tscl_x + 70, tscl_y + mol_h + 15), "对甲苯磺酰氯 (TsCl)", fill="black", font=font_label)

# --- Arrow 1a: O-H → O (deprotonation by Et3N) ---
# Start: O-H bond center, End: O atom (lone pair on O)
oh_bond = (right_o[0] + 8, right_o[1] + 5)
arrow1a_start = oh_bond
arrow1a_end = (right_o[0] - 2, right_o[1] + 20)
arrow1a_ctrl = (right_o[0] - 20, right_o[1] - 30)
draw_curved_arrow(draw, arrow1a_start, arrow1a_end, arrow1a_ctrl, color="red", width=2)
# Arrow from Et3N lone pair to H
et3n_h_start = (n_pos[0], n_pos[1] + 5)
et3n_h_end = (right_o[0] + 20, right_o[1] - 5)
et3n_h_ctrl = ((n_pos[0] + right_o[0])//2, right_o[1] - 35)
draw_curved_arrow(draw, et3n_h_start, et3n_h_end, et3n_h_ctrl, color="purple", width=2)

# --- Arrow 1b: O lone pair → S (nucleophilic attack) ---
# Start: right O lone pair, End: S atom
arrow1b_start = (right_o[0] + 5, right_o[1] + 5)
arrow1b_end = (s_pos[0] - 10, s_pos[1] + 5)
arrow1b_ctrl = ((right_o[0] + s_pos[0])//2, right_o[1] - 40)
draw_curved_arrow(draw, arrow1b_start, arrow1b_end, arrow1b_ctrl, color="blue", width=2)

# --- Arrow 1c: S-Cl bond → Cl (bond breaking, leaving group) ---
# Start: S-Cl bond center, End: Cl atom
scl_bond = (s_pos[0] + 15, s_pos[1])
arrow1c_start = scl_bond
arrow1c_end = (cl_pos[0] + 10, cl_pos[1] + 15)
arrow1c_ctrl = (scl_bond[0] + 30, scl_bond[1] - 30)
draw_curved_arrow(draw, arrow1c_start, arrow1c_end, arrow1c_ctrl, color="green", width=2)

# --- Perpendicular dashed line on S-Cl bond (standard textbook convention) ---
scl_p1 = (s_pos[0] + 5, s_pos[1])
scl_p2 = (cl_pos[0] - 5, cl_pos[1])
draw_perpendicular_dashes(draw, scl_p1, scl_p2, color="red", length=20, dash=3, width=2)

# --- TS1 label ---
ts1_box_x = (diol_x + mol_w + tscl_x) // 2 - 30
ts1_box_y = diol_y + 10
draw_dashed_rect(draw, ts1_box_x, ts1_box_y, ts1_box_x + 140, ts1_box_y + 70, "purple")
draw.text((ts1_box_x + 5, ts1_box_y + 3), "TS1", fill="purple", font=font_ts)
draw.text((ts1_box_x + 5, ts1_box_y + 25), "[O···S···Cl]⁻", fill="purple", font=font_sub)

# --- Intermediate ---
int_x = tscl_x + mol_w + 180
int_y = diol_y - 10
canvas.paste(img_int, (int_x, int_y))
# Alkoxide O lone pair
alk_o = (int_x + 340, int_y + 140)
draw.ellipse([alk_o[0]-4, alk_o[1]-4, alk_o[0]+4, alk_o[1]+4], fill="blue")
draw.ellipse([alk_o[0]+8, alk_o[1]-4, alk_o[0]+16, alk_o[1]+4], fill="blue")
draw.text((int_x + 40, int_y + mol_h + 15), "中间体: [单Ts-丙氧负离子]⁻", fill="black", font=font_label)

# --- Arrow 2a: O-H → O (second deprotonation) ---
# The remaining OH is on the left side of the chain
rem_oh = (int_x + 55, int_y + 140)
arrow2a_start = (rem_oh[0] + 8, rem_oh[1] + 5)
arrow2a_end = (rem_oh[0] - 2, rem_oh[1] + 20)
arrow2a_ctrl = (rem_oh[0] - 20, rem_oh[1] - 30)
draw_curved_arrow(draw, arrow2a_start, arrow2a_end, arrow2a_ctrl, color="red", width=2)
# Second Et3N attack
et3n2_h_start = (n_pos[0], n_pos[1] + 5)
et3n2_h_end = (rem_oh[0] + 20, rem_oh[1] - 5)
et3n2_h_ctrl = ((n_pos[0] + rem_oh[0])//2, rem_oh[1] - 35)
draw_curved_arrow(draw, et3n2_h_start, et3n2_h_end, et3n2_h_ctrl, color="purple", width=2)

# --- Arrow 2b: O lone pair → S (second SN2) ---
# Second TsCl is placed above the arrow
s2_x = int_x + mol_w + 80
s2_y = int_y - 35
# Small TsCl label
draw.text((s2_x - 10, s2_y - 25), "TsCl (第2当量)", fill="black", font=font_sub)
# S position for second TsCl
s2_pos = (s2_x + 40, s2_y + 40)
cl2_pos = (s2_x + 70, s2_y + 40)

arrow2b_start = (alk_o[0] + 5, alk_o[1] + 5)
arrow2b_end = (s2_pos[0] - 5, s2_pos[1] + 5)
arrow2b_ctrl = ((alk_o[0] + s2_pos[0])//2, alk_o[1] - 40)
draw_curved_arrow(draw, arrow2b_start, arrow2b_end, arrow2b_ctrl, color="blue", width=2)

# Arrow 2c: S-Cl bond → Cl (second leaving group)
scl2_bond = (s2_pos[0] + 10, s2_pos[1])
arrow2c_start = scl2_bond
arrow2c_end = (cl2_pos[0] + 10, cl2_pos[1] + 15)
arrow2c_ctrl = (scl2_bond[0] + 20, scl2_bond[1] - 25)
draw_curved_arrow(draw, arrow2c_start, arrow2c_end, arrow2c_ctrl, color="green", width=2)

# Perpendicular dashed on second S-Cl bond
scl2_p1 = (s2_pos[0] + 5, s2_pos[1])
scl2_p2 = (cl2_pos[0] - 5, cl2_pos[1])
draw_perpendicular_dashes(draw, scl2_p1, scl2_p2, color="red", length=18, dash=3, width=2)

# --- TS2 label ---
ts2_box_x = int_x + mol_w + 40
ts2_box_y = int_y + 15
draw_dashed_rect(draw, ts2_box_x, ts2_box_y, ts2_box_x + 140, ts2_box_y + 70, "purple")
draw.text((ts2_box_x + 5, ts2_box_y + 3), "TS2", fill="purple", font=font_ts)
draw.text((ts2_box_x + 5, ts2_box_y + 25), "[O···S···Cl]⁻", fill="purple", font=font_sub)

# --- Product ---
prod_x = int_x + mol_w + 250
prod_y = int_y - 30
canvas.paste(img_prod, (prod_x, prod_y))
draw.text((prod_x + 80, prod_y + mol_h + 55), "产物: 1,3-丙二醇二对甲苯磺酸酯", fill="black", font=font_label)

# --- Legend (bottom right of pathway) ---
leg_x = W - 340
leg_y = path_y + 45
draw.text((leg_x, leg_y), "电子推动标准 (参考教材):", fill="black", font=font_label)

draw_curved_arrow(draw, (leg_x, leg_y + 28), (leg_x + 35, leg_y + 28), (leg_x + 17, leg_y + 10), color="red", width=2)
draw.text((leg_x + 45, leg_y + 20), "O-H 键电子 → O (去质子化)", fill="red", font=font_sub)

draw_curved_arrow(draw, (leg_x, leg_y + 55), (leg_x + 35, leg_y + 55), (leg_x + 17, leg_y + 37), color="blue", width=2)
draw.text((leg_x + 45, leg_y + 47), "O 孤对电子 → S (亲核进攻)", fill="blue", font=font_sub)

draw_curved_arrow(draw, (leg_x, leg_y + 82), (leg_x + 35, leg_y + 82), (leg_x + 17, leg_y + 64), color="green", width=2)
draw.text((leg_x + 45, leg_y + 74), "S-Cl 键电子 → Cl (键断裂)", fill="green", font=font_sub)

draw.line([(leg_x, leg_y + 105), (leg_x + 30, leg_y + 105)], fill="red", width=2)
for i in range(0, 30, 6):
    draw.line([(leg_x + i, leg_y + 100), (leg_x + i + 3, leg_y + 100)], fill="red", width=2)
    draw.line([(leg_x + i, leg_y + 110), (leg_x + i + 3, leg_y + 110)], fill="red", width=2)
draw.text((leg_x + 45, leg_y + 96), "⊥ 虚线 = 键断裂 (中点垂直)", fill="red", font=font_sub)

draw.line([(leg_x, leg_y + 130), (leg_x + 25, leg_y + 130)], fill="purple", width=2)
for i in range(0, 25, 6):
    draw.line([(leg_x + i, leg_y + 125), (leg_x + i + 3, leg_y + 125)], fill="purple", width=2)
    draw.line([(leg_x + i, leg_y + 135), (leg_x + i + 3, leg_y + 135)], fill="purple", width=2)
draw.text((leg_x + 45, leg_y + 122), "⊥ 虚线 = Et3N 夺 H⁺", fill="purple", font=font_sub)

# === SECTION 2: Energy Profile ===
eng_y = path_y + path_h + 35
eng_h = 440

draw.text((M, eng_y), "反应能垒图 (双步SN2, 放热)", fill="black", font=font_section)
draw.rectangle([M, eng_y + 30, W - M, eng_y + eng_h], outline="#333", width=2)

# Axis
ax_x = M + 60
ax_y1 = eng_y + 50
ax_y2 = eng_y + eng_h - 50
draw.line([(ax_x, ax_y1), (ax_x, ax_y2)], fill="black", width=2)
draw.polygon([(ax_x, ax_y1), (ax_x - 6, ax_y1 + 12), (ax_x + 6, ax_y1 + 12)], fill="black")
draw.text((ax_x - 40, ax_y1 + 5), "E", fill="black", font=font_label)

rc_x2 = W - M - 50
draw.line([(ax_x, ax_y2), (rc_x2, ax_y2)], fill="black", width=2)
draw.polygon([(rc_x2, ax_y2), (rc_x2 - 12, ax_y2 - 6), (rc_x2 - 12, ax_y2 + 6)], fill="black")
draw.text((rc_x2 - 50, ax_y2 + 15), "反应坐标", fill="black", font=font_label)

base_y = ax_y2 - 30
scale = 12

# Energy levels
r_y = base_y - 0 * scale
r_x1 = ax_x + 80
r_x2 = ax_x + 280
draw.line([(r_x1, r_y), (r_x2, r_y)], fill="black", width=3)
draw.text((r_x1 + 20, r_y - 25), "反应物", fill="black", font=font_label)
draw.text((r_x1 + 20, r_y + 5), "0 kJ/mol", fill="gray", font=font_energy)

# Et3N + H⁺ intermediate
draw.text((r_x1 + 20, r_y - 50), "Et3N + H⁺", fill="purple", font=font_energy)

# TS1
ts1_ey = base_y - 15 * scale
ts1_ex1 = ax_x + 400
ts1_ex2 = ax_x + 520
draw.line([(ts1_ex1, ts1_ey), (ts1_ex2, ts1_ey)], fill="red", width=2)
draw.text((ts1_ex1 + 10, ts1_ey - 25), "TS1", fill="red", font=font_label)
draw.text((ts1_ex1 + 5, ts1_ey + 5), "+15", fill="gray", font=font_energy)

# R → TS1
for i in range(20):
    t = i / 20.0
    x = r_x2 + (ts1_ex1 - r_x2) * t
    y = r_y + (ts1_ey - r_y) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = r_x2 + (ts1_ex1 - r_x2) * prev_t
        prev_y = r_y + (ts1_ey - r_y) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# Intermediate 1 (mono-Ts-alkoxide + Cl⁻ + Et3NH⁺)
int_ey = base_y - 5 * scale
int_ex1 = ax_x + 620
int_ex2 = ax_x + 820
draw.line([(int_ex1, int_ey), (int_ex2, int_ey)], fill="blue", width=3)
draw.text((int_ex1 + 30, int_ey - 25), "中间体", fill="blue", font=font_label)
draw.text((int_ex1 + 30, int_ey + 5), "+5", fill="gray", font=font_energy)
draw.text((int_ex1 + 30, int_ey - 45), "[mono-Ts-O⁻] + Et3NH⁺ + Cl⁻", fill="blue", font=font_energy)

# TS1 → INT
for i in range(20):
    t = i / 20.0
    x = ts1_ex2 + (int_ex1 - ts1_ex2) * t
    y = ts1_ey + (int_ey - ts1_ey) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = ts1_ex2 + (int_ex1 - ts1_ex2) * prev_t
        prev_y = ts1_ey + (int_ey - ts1_ey) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# TS2
ts2_ey = base_y - 12 * scale
ts2_ex1 = ax_x + 900
ts2_ex2 = ax_x + 1020
draw.line([(ts2_ex1, ts2_ey), (ts2_ex2, ts2_ey)], fill="red", width=2)
draw.text((ts2_ex1 + 10, ts2_ey - 25), "TS2", fill="red", font=font_label)
draw.text((ts2_ex1 + 5, ts2_ey + 5), "+12", fill="gray", font=font_energy)

# INT → TS2
for i in range(20):
    t = i / 20.0
    x = int_ex2 + (ts2_ex1 - int_ex2) * t
    y = int_ey + (ts2_ey - int_ey) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = int_ex2 + (ts2_ex1 - int_ex2) * prev_t
        prev_y = int_ey + (ts2_ey - int_ey) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# Products
p_y = base_y - (-8) * scale
p_x1 = ax_x + 1120
p_x2 = ax_x + 1320
draw.line([(p_x1, p_y), (p_x2, p_y)], fill="green", width=3)
draw.text((p_x1 + 30, p_y - 25), "产物", fill="green", font=font_label)
draw.text((p_x1 + 30, p_y + 5), "−8 (放热)", fill="green", font=font_energy)

# TS2 → P
for i in range(20):
    t = i / 20.0
    x = ts2_ex2 + (p_x1 - ts2_ex2) * t
    y = ts2_ey + (p_y - ts2_ey) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = ts2_ex2 + (p_x1 - ts2_ex2) * prev_t
        prev_y = ts2_ey + (p_y - ts2_ey) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# Labels
draw.text((ts1_ex1 - 30, (r_y + ts1_ey) // 2 - 10), "Ea1", fill="red", font=font_label)
draw.text((ts2_ex1 - 30, (int_ey + ts2_ey) // 2 - 10), "Ea2", fill="red", font=font_label)
mid_x = (r_x1 + p_x2) // 2
mid_y = (r_y + p_y) // 2
draw.text((mid_x - 30, p_y - 30), "ΔH < 0 (放热)", fill="green", font=font_label)

# Dashed ΔH line
for i in range(0, p_x2 - r_x1, 10):
    x = r_x1 + i
    if i % 20 == 0:
        draw.line([(x, r_y), (x + 5, r_y)], fill="green", width=1)

# === Save ===
out_path = os.path.join(OUT, "mechanism_v3_standard.png")
canvas.save(out_path)
print(f"Saved: {out_path}")
