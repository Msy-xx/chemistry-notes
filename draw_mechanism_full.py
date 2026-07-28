#!/usr/bin/env python3
"""
Full reaction mechanism in one diagram:
- Top: reaction pathway with curved arrows (electron pushing)
- Bottom: energy profile diagram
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
FONT_EN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def load_font(size, bold=False):
    try:
        if bold:
            return ImageFont.truetype(FONT_B, size)
        return ImageFont.truetype(FONT_R, size)
    except:
        try:
            return ImageFont.truetype(FONT_EN, size)
        except:
            return ImageFont.load_default()

font_title = load_font(32, True)
font_section = load_font(22, True)
font_label = load_font(18)
font_sub = load_font(14)
font_ts = load_font(16, True)
font_energy = load_font(12)

def draw_mol(smiles, w, h):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(w, h)
    opts = drawer.drawOptions()
    opts.padding = 0.08
    opts.atomLabelFontSize = 13
    opts.bondLineWidth = 3
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    return Image.open(BytesIO(drawer.GetDrawingText()))

def draw_curved_arrow(draw, start, end, ctrl, color="red", width=2, head_len=12):
    """Draw a curved arrow using quadratic Bezier."""
    points = []
    for t in range(0, 101, 2):
        t /= 100.0
        # Quadratic Bezier: B(t) = (1-t)^2 * P0 + 2(1-t)t * P1 + t^2 * P2
        x = (1-t)**2 * start[0] + 2*(1-t)*t * ctrl[0] + t**2 * end[0]
        y = (1-t)**2 * start[1] + 2*(1-t)*t * ctrl[1] + t**2 * end[1]
        points.append((x, y))
    
    for i in range(len(points)-1):
        draw.line([points[i], points[i+1]], fill=color, width=width)
    
    # Arrowhead at end
    dx = end[0] - ctrl[0]
    dy = end[1] - ctrl[1]
    angle = math.atan2(dy, dx)
    
    # Two arrowhead lines
    a1 = angle + math.pi * 0.75
    a2 = angle - math.pi * 0.75
    
    h1 = (end[0] + head_len * math.cos(a1), end[1] + head_len * math.sin(a1))
    h2 = (end[0] + head_len * math.cos(a2), end[1] + head_len * math.sin(a2))
    
    draw.polygon([end, h1, h2], fill=color)

def draw_dashed_bond(draw, p1, p2, color="gray", dash=8, width=2):
    """Draw a dashed line between two points."""
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    dist = math.sqrt(dx*dx + dy*dy)
    if dist < 1:
        return
    steps = int(dist / (dash * 2))
    for i in range(steps):
        s = i * 2 * dash / dist
        e = (i * 2 + 1) * dash / dist
        if e > 1:
            e = 1
        sx = p1[0] + dx * s
        sy = p1[1] + dy * s
        ex = p1[0] + dx * e
        ey = p1[1] + dy * e
        draw.line([(sx, sy), (ex, ey)], fill=color, width=width)

# ==================== MOLECULES ====================
mol_w, mol_h = 350, 220

# Reactants
img_diol = draw_mol("OCCCO", mol_w, mol_h)
img_tscl = draw_mol("CC1=CC=C(S(=O)(Cl)=O)C=C1", mol_w, mol_h)
img_ete3n = draw_mol("CCN(CC)CC", 200, 120)

# Intermediate: mono-Ts-alkoxide
img_int = draw_mol("O=S(=O)(c1ccc(C)cc1)OCCC[O-]", mol_w, mol_h)

# Product
img_prod = draw_mol("Cc1ccc(S(=O)(=O)OCCCOS(=O)(=O)c2ccc(C)cc2)cc1", mol_w + 80, mol_h + 40)

# TS1: partial bond forming
# TS2: final product-like

# ==================== LAYOUT ====================
W = 2400
H = 1300
M = 40

canvas = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(canvas)

# Title
draw.text((W//2 - 280, 15), "1,3-丙二醇二对甲苯磺酰化反应机理", fill="black", font=font_title)

# === SECTION 1: Reaction Pathway (top half) ===
path_y = 70
path_h = 520

# Draw section label
draw.text((M, path_y), "反应路径与电子推动", fill="black", font=font_section)

# Draw outer box
draw.rectangle([M, path_y + 30, W - M, path_y + path_h], outline="#333", width=2)

# Position molecules in a row
center_y = path_y + 80 + mol_h // 2

# Left: Diol + Et3N (vertical stack)
diol_x = M + 30
diol_y = path_y + 60

canvas.paste(img_diol, (diol_x, diol_y))
draw.text((diol_x + 50, diol_y + mol_h + 10), "1,3-丙二醇", fill="black", font=font_label)

# Et3N above diol
ete3n_x = diol_x + mol_w - 80
ete3n_y = diol_y - 50
canvas.paste(img_ete3n, (ete3n_x, ete3n_y))
draw.text((ete3n_x + 20, ete3n_y - 20), "Et3N (缚酸剂)", fill="#0066cc", font=font_sub)

# TsCl to the right
tscl_x = diol_x + mol_w + 150
tscl_y = diol_y + 30
canvas.paste(img_tscl, (tscl_x, tscl_y))
draw.text((tscl_x + 70, tscl_y + mol_h + 10), "对甲苯磺酰氯 (TsCl)", fill="black", font=font_label)

# Arrow 1: Diol → Intermediate (deprotonation + SN2)
# Show curved arrows for electron pushing
# Arrow 1a: O-H bond electrons to O (lone pair)
# From diol's OH to the O center
arrow1a_start = (diol_x + 80, diol_y + 80)  # near OH
arrow1a_end = (diol_x + 120, diol_y + 50)
arrow1a_ctrl = (diol_x + 60, diol_y + 20)
draw_curved_arrow(draw, arrow1a_start, arrow1a_end, arrow1a_ctrl, color="red", width=2)

# Arrow 1b: Lone pair on O attacks S in TsCl
arrow1b_start = (diol_x + 200, diol_y + 80)
arrow1b_end = (tscl_x + 150, tscl_y + 60)
arrow1b_ctrl = (diol_x + 280, diol_y + 10)
draw_curved_arrow(draw, arrow1b_start, arrow1b_end, arrow1b_ctrl, color="blue", width=2)

# Arrow 1c: S-Cl bond electrons to Cl (leaving group)
arrow1c_start = (tscl_x + 200, tscl_y + 80)
arrow1c_end = (tscl_x + 240, tscl_y + 120)
arrow1c_ctrl = (tscl_x + 260, tscl_y + 60)
draw_curved_arrow(draw, arrow1c_start, arrow1c_end, arrow1c_ctrl, color="green", width=2)

# Label arrows
# draw.text((diol_x + 40, diol_y - 30), "−H⁺", fill="red", font=font_sub)
# draw.text((diol_x + 220, diol_y - 10), "SN2", fill="blue", font=font_sub)

# Intermediate
int_x = tscl_x + mol_w + 150
int_y = diol_y
canvas.paste(img_int, (int_x, int_y))
draw.text((int_x + 50, int_y + mol_h + 10), "中间体: 单Ts-烷氧负离子", fill="black", font=font_label)

# Arrow 2: Intermediate → Product (second SN2)
arrow2_start = (int_x + 200, int_y + 100)
arrow2_end = (int_x + 350, int_y + 80)
arrow2_ctrl = (int_x + 280, int_y + 10)
draw_curved_arrow(draw, arrow2_start, arrow2_end, arrow2_ctrl, color="blue", width=2)

# Arrow 2b: second deprotonation
arrow2b_start = (int_x + 50, int_y + 60)
arrow2b_end = (int_x + 80, int_y + 30)
arrow2b_ctrl = (int_x + 20, int_y + 10)
draw_curved_arrow(draw, arrow2b_start, arrow2b_end, arrow2b_ctrl, color="red", width=2)

# Product
prod_x = int_x + mol_w + 200
prod_y = int_y - 30
canvas.paste(img_prod, (prod_x, prod_y))
draw.text((prod_x + 100, prod_y + mol_h + 50), "产物: 1,3-丙二醇二对甲苯磺酸酯", fill="black", font=font_label)

# --- Transition State 1 annotation ---
# Draw a rectangle around TS1 region with dotted corners
ts1_x = (diol_x + tscl_x) // 2 + 80
ts1_y = diol_y - 20
ts1_w = 160
ts1_h = 180
# Dashed rectangle manually
def draw_dashed_rect(draw, x1, y1, x2, y2, color, dash=8):
    w = x2 - x1
    h = y2 - y1
    # Top
    for i in range(0, w, dash*2):
        draw.line([(x1 + i, y1), (min(x1 + i + dash, x2), y1)], fill=color, width=2)
    # Bottom
    for i in range(0, w, dash*2):
        draw.line([(x1 + i, y2), (min(x1 + i + dash, x2), y2)], fill=color, width=2)
    # Left
    for i in range(0, h, dash*2):
        draw.line([(x1, y1 + i), (x1, min(y1 + i + dash, y2))], fill=color, width=2)
    # Right
    for i in range(0, h, dash*2):
        draw.line([(x2, y1 + i), (x2, min(y1 + i + dash, y2))], fill=color, width=2)

draw_dashed_rect(draw, ts1_x, ts1_y, ts1_x + ts1_w, ts1_y + ts1_h, "purple")
draw.text((ts1_x + 10, ts1_y - 25), "TS1", fill="purple", font=font_ts)
# Partial bonds in TS1
draw_dashed_bond(draw, (ts1_x + 40, ts1_y + 80), (ts1_x + 80, ts1_y + 60), color="purple")
draw_dashed_bond(draw, (ts1_x + 100, ts1_y + 80), (ts1_x + 140, ts1_y + 100), color="purple")
draw.text((ts1_x + 20, ts1_y + 110), "O···S 部分成键", fill="purple", font=font_sub)
draw.text((ts1_x + 20, ts1_y + 130), "S···Cl 部分断裂", fill="purple", font=font_sub)

# --- Transition State 2 annotation ---
ts2_x = (int_x + prod_x) // 2 + 50
ts2_y = int_y - 20
ts2_w = 160
ts2_h = 180
draw_dashed_rect(draw, ts2_x, ts2_y, ts2_x + ts2_w, ts2_y + ts2_h, "purple")
draw.text((ts2_x + 10, ts2_y - 25), "TS2", fill="purple", font=font_ts)
draw_dashed_bond(draw, (ts2_x + 40, ts2_y + 80), (ts2_x + 80, ts2_y + 60), color="purple")
draw_dashed_bond(draw, (ts2_x + 100, ts2_y + 80), (ts2_x + 140, ts2_y + 100), color="purple")
draw.text((ts2_x + 20, ts2_y + 110), "O···S 部分成键", fill="purple", font=font_sub)
draw.text((ts2_x + 20, ts2_y + 130), "S···Cl 部分断裂", fill="purple", font=font_sub)

# Legend for arrows
leg_x = W - 350
leg_y = path_y + 50
draw.text((leg_x, leg_y), "电子推动图例:", fill="black", font=font_label)
draw_curved_arrow(draw, (leg_x, leg_y + 30), (leg_x + 40, leg_y + 30), (leg_x + 20, leg_y + 10), color="red", width=2)
draw.text((leg_x + 50, leg_y + 20), "O-H 去质子化", fill="red", font=font_sub)
draw_curved_arrow(draw, (leg_x, leg_y + 60), (leg_x + 40, leg_y + 60), (leg_x + 20, leg_y + 40), color="blue", width=2)
draw.text((leg_x + 50, leg_y + 50), "O 亲核进攻 S", fill="blue", font=font_sub)
draw_curved_arrow(draw, (leg_x, leg_y + 90), (leg_x + 40, leg_y + 90), (leg_x + 20, leg_y + 70), color="green", width=2)
draw.text((leg_x + 50, leg_y + 80), "S-Cl 键断裂", fill="green", font=font_sub)

# === SECTION 2: Energy Profile (bottom half) ===
eng_y = path_y + path_h + 40
eng_h = 420

draw.text((M, eng_y), "反应能垒图", fill="black", font=font_section)
draw.rectangle([M, eng_y + 30, W - M, eng_y + eng_h], outline="#333", width=2)

# Energy axis
ax_x = M + 60
ax_y1 = eng_y + 50
ax_y2 = eng_y + eng_h - 50
draw.line([(ax_x, ax_y1), (ax_x, ax_y2)], fill="black", width=2)
draw.polygon([(ax_x, ax_y1), (ax_x - 6, ax_y1 + 12), (ax_x + 6, ax_y1 + 12)], fill="black")
draw.text((ax_x - 40, ax_y1 + 5), "E", fill="black", font=font_label)

# Reaction coordinate axis
rc_x1 = ax_x
rc_x2 = W - M - 50
draw.line([(rc_x1, ax_y2), (rc_x2, ax_y2)], fill="black", width=2)
draw.polygon([(rc_x2, ax_y2), (rc_x2 - 12, ax_y2 - 6), (rc_x2 - 12, ax_y2 + 6)], fill="black")
draw.text((rc_x2 - 30, ax_y2 + 15), "反应坐标", fill="black", font=font_label)

# Energy levels (relative, arbitrary units)
# Reactants: 0
# TS1: +15
# Intermediate: +5  
# TS2: +12
# Products: -8 (exothermic overall)

base_y = ax_y2 - 30
scale = 12  # px per energy unit

# Reactants level
r_y = base_y - 0 * scale
r_x1 = ax_x + 80
r_x2 = ax_x + 280
draw.line([(r_x1, r_y), (r_x2, r_y)], fill="black", width=3)
draw.text((r_x1 + 20, r_y - 25), "反应物", fill="black", font=font_label)
draw.text((r_x1 + 20, r_y + 5), "0 kJ/mol", fill="gray", font=font_energy)

# TS1
ts1_y = base_y - 15 * scale
ts1_x1 = ax_x + 400
ts1_x2 = ax_x + 520
draw.line([(ts1_x1, ts1_y), (ts1_x2, ts1_y)], fill="red", width=2)
draw.text((ts1_x1 + 10, ts1_y - 25), "TS1", fill="red", font=font_label)
draw.text((ts1_x1 + 5, ts1_y + 5), "+15", fill="gray", font=font_energy)

# Connect R → TS1 (uphill)
for i in range(20):
    t = i / 20.0
    x = r_x2 + (ts1_x1 - r_x2) * t
    y = r_y + (ts1_y - r_y) * (t * t)  # parabolic
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = r_x2 + (ts1_x1 - r_x2) * prev_t
        prev_y = r_y + (ts1_y - r_y) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# Intermediate
int_ey = base_y - 5 * scale
int_ex1 = ax_x + 620
int_ex2 = ax_x + 820
draw.line([(int_ex1, int_ey), (int_ex2, int_ey)], fill="blue", width=3)
draw.text((int_ex1 + 30, int_ey - 25), "中间体", fill="blue", font=font_label)
draw.text((int_ex1 + 30, int_ey + 5), "+5", fill="gray", font=font_energy)

# Connect TS1 → INT (downhill)
for i in range(20):
    t = i / 20.0
    x = ts1_x2 + (int_ex1 - ts1_x2) * t
    y = ts1_y + (int_ey - ts1_y) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = ts1_x2 + (int_ex1 - ts1_x2) * prev_t
        prev_y = ts1_y + (int_ey - ts1_y) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# TS2
ts2_ey = base_y - 12 * scale
ts2_ex1 = ax_x + 900
ts2_ex2 = ax_x + 1020
draw.line([(ts2_ex1, ts2_ey), (ts2_ex2, ts2_ey)], fill="red", width=2)
draw.text((ts2_ex1 + 10, ts2_ey - 25), "TS2", fill="red", font=font_label)
draw.text((ts2_ex1 + 5, ts2_ey + 5), "+12", fill="gray", font=font_energy)

# Connect INT → TS2 (uphill)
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

# Connect TS2 → P (downhill)
for i in range(20):
    t = i / 20.0
    x = ts2_ex2 + (p_x1 - ts2_ex2) * t
    y = ts2_ey + (p_y - ts2_ey) * (t * t)
    if i > 0:
        prev_t = (i - 1) / 20.0
        prev_x = ts2_ex2 + (p_x1 - ts2_ex2) * prev_t
        prev_y = ts2_ey + (p_y - ts2_ey) * (prev_t * prev_t)
        draw.line([(prev_x, prev_y), (x, y)], fill="black", width=2)

# Overall arrow: Reactants → Products (exothermic)
arr_x = r_x1 + (p_x2 - r_x1) // 2
arr_y = p_y - 80
# draw.polygon([(arr_x, arr_y), (arr_x - 10, arr_y - 5), (arr_x - 10, arr_y + 5)], fill="green")
# draw.text((arr_x - 30, arr_y - 20), "ΔH < 0", fill="green", font=font_label)

# Activation energy labels
Ea1 = "Ea1"
Ea2 = "Ea2"
draw.text((ts1_x1 - 30, (r_y + ts1_y) // 2 - 10), Ea1, fill="red", font=font_label)
draw.text((ts2_ex1 - 30, (int_ey + ts2_ey) // 2 - 10), Ea2, fill="red", font=font_label)

# ΔH label
mid_x = (r_x1 + p_x2) // 2
mid_y = (r_y + p_y) // 2
draw.text((mid_x - 20, p_y - 30), "ΔH < 0 (放热)", fill="green", font=font_label)

# Dashed line from reactants to products level
# draw.line([(r_x1, r_y), (p_x2, r_y)], fill="green", width=1, dash=(4, 4))

# === Save ===
out_path = os.path.join(OUT, "mechanism_full.png")
canvas.save(out_path)
print(f"Saved: {out_path}")
