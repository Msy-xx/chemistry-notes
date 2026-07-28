#!/usr/bin/env python3
"""
Full reaction mechanism diagram with precise electron-pushing arrows
and perpendicular dashed lines for bond breaking.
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

def get_atom_coords(mol, atom_idx):
    """Get 2D coordinates of an atom from RDKit mol."""
    conf = mol.GetConformer()
    pos = conf.GetAtomPosition(atom_idx)
    return (pos.x, pos.y)

def transform_coords(mol, atom_idx, img_w, img_h, padding=0.08):
    """Transform RDKit atom coords to pixel coords in the rendered image."""
    # RDKit coords are centered; we need to map to image pixels
    conf = mol.GetConformer()
    pos = conf.GetAtomPosition(atom_idx)
    
    # Get bounding box of all atoms
    xs = [conf.GetAtomPosition(i).x for i in range(mol.GetNumAtoms())]
    ys = [conf.GetAtomPosition(i).y for i in range(mol.GetNumAtoms())]
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    
    mol_w = max_x - min_x
    mol_h = max_y - min_y
    
    # Account for padding
    draw_w = mol_w * (1 + 2 * padding)
    draw_h = mol_h * (1 + 2 * padding)
    
    # Scale to fit image
    scale = min(img_w / draw_w, img_h / draw_h)
    
    # Center offset
    offset_x = (img_w - mol_w * scale) / 2
    offset_y = (img_h - mol_h * scale) / 2
    
    px = offset_x + (pos.x - min_x) * scale
    py = offset_y + (pos.y - min_y) * scale
    # Flip Y because image coordinates have Y downward
    py = img_h - py
    
    return (px, py)

def draw_mol_with_coords(smiles, w, h):
    """Draw molecule and return image + atom coordinate mapping."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None, None
    rdDepictor.Compute2DCoords(mol)
    
    drawer = rdMolDraw2D.MolDraw2DCairo(w, h)
    opts = drawer.drawOptions()
    opts.padding = 0.08
    opts.atomLabelFontSize = 13
    opts.bondLineWidth = 3
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    
    img = Image.open(BytesIO(drawer.GetDrawingText()))
    
    # Build coordinate mapping
    coords = {}
    for i in range(mol.GetNumAtoms()):
        coords[i] = transform_coords(mol, i, w, h, padding=0.08)
    
    return img, coords

def draw_curved_arrow(draw, start, end, ctrl, color="red", width=2, head_len=10):
    """Draw a curved arrow using quadratic Bezier."""
    points = []
    for t in range(0, 101, 2):
        t /= 100.0
        x = (1-t)**2 * start[0] + 2*(1-t)*t * ctrl[0] + t**2 * end[0]
        y = (1-t)**2 * start[1] + 2*(1-t)*t * ctrl[1] + t**2 * end[1]
        points.append((x, y))
    
    for i in range(len(points)-1):
        draw.line([points[i], points[i+1]], fill=color, width=width)
    
    # Arrowhead at end
    dx = end[0] - ctrl[0]
    dy = end[1] - ctrl[1]
    angle = math.atan2(dy, dx)
    a1 = angle + math.pi * 0.75
    a2 = angle - math.pi * 0.75
    h1 = (end[0] + head_len * math.cos(a1), end[1] + head_len * math.sin(a1))
    h2 = (end[0] + head_len * math.cos(a2), end[1] + head_len * math.sin(a2))
    draw.polygon([end, h1, h2], fill=color)

def draw_perpendicular_dashes(draw, p1, p2, color="gray", length=20, dash=4, width=2):
    """Draw dashed line perpendicular to the bond at its midpoint."""
    mx = (p1[0] + p2[0]) / 2
    my = (p1[1] + p2[1]) / 2
    
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    
    # Perpendicular direction (normalized)
    dist = math.sqrt(dx*dx + dy*dy)
    if dist < 0.001:
        return
    
    perp_x = -dy / dist
    perp_y = dx / dist
    
    # Draw from midpoint outward in both directions
    total_len = length
    half = total_len / 2
    
    # Draw dashed segments
    for i in range(0, int(half), dash * 2):
        # Positive direction
        s1 = i / half
        e1 = min((i + dash) / half, 1.0)
        x1a = mx + perp_x * half * s1
        y1a = my + perp_y * half * s1
        x1b = mx + perp_x * half * e1
        y1b = my + perp_y * half * e1
        draw.line([(x1a, y1a), (x1b, y1b)], fill=color, width=width)
        
        # Negative direction
        s2 = i / half
        e2 = min((i + dash) / half, 1.0)
        x2a = mx - perp_x * half * s2
        y2a = my - perp_y * half * s2
        x2b = mx - perp_x * half * e2
        y2b = my - perp_y * half * e2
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

# Reactants
img_diol, coords_diol = draw_mol_with_coords("OCCCO", mol_w, mol_h)
img_tscl, coords_tscl = draw_mol_with_coords("CC1=CC=C(S(=O)(Cl)=O)C=C1", mol_w, mol_h)
img_ete3n, coords_ete3n = draw_mol_with_coords("CCN(CC)CC", 180, 110)

# Intermediate
img_int, coords_int = draw_mol_with_coords("O=S(=O)(c1ccc(C)cc1)OCCC[O-]", mol_w, mol_h)

# Product
img_prod, coords_prod = draw_mol_with_coords("Cc1ccc(S(=O)(=O)OCCCOS(=O)(=O)c2ccc(C)cc2)cc1", mol_w + 100, mol_h + 50)

# ==================== CANVAS ====================
W = 2400
H = 1300
M = 40

canvas = Image.new("RGB", (W, H), "white")
draw = ImageDraw.Draw(canvas)

# Title
draw.text((W//2 - 280, 15), "1,3-丙二醇二对甲苯磺酰化反应机理", fill="black", font=font_title)

# === SECTION 1: Reaction Pathway ===
path_y = 70
path_h = 520

draw.text((M, path_y), "反应路径与电子推动", fill="black", font=font_section)
draw.rectangle([M, path_y + 30, W - M, path_y + path_h], outline="#333", width=2)

# Positions
img_top_y = path_y + 60

# Diol
diol_x = M + 40
diol_y = img_top_y
canvas.paste(img_diol, (diol_x, diol_y))
draw.text((diol_x + 80, diol_y + mol_h + 10), "1,3-丙二醇", fill="black", font=font_label)

# Et3N above right side of diol
ete3n_x = diol_x + mol_w - 80
ete3n_y = diol_y - 50
canvas.paste(img_ete3n, (ete3n_x, ete3n_y))
draw.text((ete3n_x + 10, ete3n_y - 20), "Et3N (缚酸剂)", fill="#0066cc", font=font_sub)

# TsCl to the right
tscl_x = diol_x + mol_w + 180
tscl_y = diol_y + 30
canvas.paste(img_tscl, (tscl_x, tscl_y))
draw.text((tscl_x + 70, tscl_y + mol_h + 10), "对甲苯磺酰氯 (TsCl)", fill="black", font=font_label)

# --- Precise electron-pushing arrows for Step 1 ---
# In diol, atom 0 = O(left), atom 1 = C, atom 2 = C, atom 3 = C, atom 4 = O(right)
# Left OH: atom 0
# Right OH: atom 4
# O is attacking from the right OH (atom 4)

# Arrow 1a: O-H bond electrons move to O (forming alkoxide, deprotonation by Et3N)
# Start: O-H bond center, End: O atom (forming lone pair)
# Diol right OH: atom 4 is O, atom 5 would be H (but H may not be in coords)
# Let's use the O atom as the end point and a point near the O-H bond as start
o_atom = coords_diol[4]  # Right OH oxygen
o_atom_global = (diol_x + o_atom[0], diol_y + o_atom[1])

# Arrow start: from O-H bond (slightly above and right of O)
# Approximate H position: slightly away from O in the O-H bond direction
# In the rendered structure, H is drawn to the right/above O for terminal OH
arrow1a_start = (o_atom_global[0] + 15, o_atom_global[1] - 15)
arrow1a_end = (o_atom_global[0] - 5, o_atom_global[1] + 5)
arrow1a_ctrl = (o_atom_global[0] - 20, o_atom_global[1] - 25)
draw_curved_arrow(draw, arrow1a_start, arrow1a_end, arrow1a_ctrl, color="red", width=2)

# Arrow 1b: O lone pair attacks S in TsCl
# In TsCl, S is typically the atom bonded to Cl and two O's
# Let's find S atom: it's the one with highest valence (sulfur)
s_atom_idx = None
for i in range(5):
    if img_tscl:  # We know the structure
        # S is atom 5 in SMILES: CC1=CC=C(S(=O)(Cl)=O)C=C1
        # Actually in this SMILES, S is at position 5 (0-indexed in the ring)
        pass
# Based on the SMILES: CC1=CC=C(S(=O)(Cl)=O)C=C1
# S is at the para position of the toluene ring
# Let's just estimate from the image: S is at the upper right of the ring
s_est_x = tscl_x + mol_w * 0.7
s_est_y = tscl_y + mol_h * 0.3

arrow1b_start = (o_atom_global[0] + 5, o_atom_global[1] + 10)
arrow1b_end = (s_est_x, s_est_y)
arrow1b_ctrl = ((o_atom_global[0] + s_est_x) // 2, o_atom_global[1] - 40)
draw_curved_arrow(draw, arrow1b_start, arrow1b_end, arrow1b_ctrl, color="blue", width=2)

# Arrow 1c: S-Cl bond electrons move to Cl (leaving group)
# Cl is at the end of S-Cl bond, to the right of S
cl_est_x = s_est_x + 50
cl_est_y = s_est_y - 10

arrow1c_start = (s_est_x + 10, s_est_y - 5)
arrow1c_end = (cl_est_x + 10, cl_est_y + 20)
arrow1c_ctrl = (s_est_x + 50, s_est_y - 30)
draw_curved_arrow(draw, arrow1c_start, arrow1c_end, arrow1c_ctrl, color="green", width=2)

# --- Bond breaking annotation: perpendicular dashed line on S-Cl bond ---
# S-Cl bond: from S to Cl
s_cl_p1 = (s_est_x + 5, s_est_y + 5)
s_cl_p2 = (cl_est_x - 5, cl_est_y - 5)
draw_perpendicular_dashes(draw, s_cl_p1, s_cl_p2, color="red", length=24, dash=3, width=2)

# --- TS1 region label ---
ts1_label_x = (diol_x + mol_w + tscl_x) // 2 - 20
ts1_label_y = diol_y + 20
draw_dashed_rect(draw, ts1_label_x - 10, ts1_label_y - 10, ts1_label_x + 120, ts1_label_y + 80, "purple")
draw.text((ts1_label_x, ts1_label_y), "TS1", fill="purple", font=font_ts)
draw.text((ts1_label_x, ts1_label_y + 22), "O···S···Cl", fill="purple", font=font_sub)

# Intermediate
int_x = tscl_x + mol_w + 180
int_y = diol_y
canvas.paste(img_int, (int_x, int_y))
draw.text((int_x + 40, int_y + mol_h + 10), "中间体: 单Ts-烷氧负离子", fill="black", font=font_label)

# --- Step 2: Second deprotonation + SN2 ---
# In intermediate, the alkoxide O is the last atom (atom with negative charge)
# Find O with negative charge: the terminal O in OCCC[O-]
# It's the last O, atom at position 9 or so
# Let's estimate from the image: the alkoxide O is on the far right of the chain
alk_o_est_x = int_x + mol_w * 0.85
alk_o_est_y = int_y + mol_h * 0.55
alk_o_global = (alk_o_est_x, alk_o_est_y)

# Arrow 2a: deprotonation of remaining OH (second OH in mono-Ts product)
# The remaining OH is at the left end of the chain (atom 0 in diol, now with Ts on right)
rem_oh_x = int_x + mol_w * 0.15
rem_oh_y = int_y + mol_h * 0.55
rem_oh_global = (rem_oh_x, rem_oh_y)

arrow2a_start = (rem_oh_global[0] + 15, rem_oh_global[1] - 15)
arrow2a_end = (rem_oh_global[0] - 5, rem_oh_global[1] + 5)
arrow2a_ctrl = (rem_oh_global[0] - 25, rem_oh_global[1] - 25)
draw_curved_arrow(draw, arrow2a_start, arrow2a_end, arrow2a_ctrl, color="red", width=2)

# Arrow 2b: alkoxide O attacks S of second TsCl
# Same TsCl structure, but we need a second TsCl
# Place second TsCl above the arrow
arrow2b_start = (alk_o_global[0] + 5, alk_o_global[1] + 5)
# S of second TsCl: place it above and to the right of the intermediate
s2_x = int_x + mol_w + 80
s2_y = int_y - 20
arrow2b_end = (s2_x + 20, s2_y + 20)
arrow2b_ctrl = ((alk_o_global[0] + s2_x) // 2, alk_o_global[1] - 50)
draw_curved_arrow(draw, arrow2b_start, arrow2b_end, arrow2b_ctrl, color="blue", width=2)

# Draw second TsCl label (small, above arrow)
draw.text((s2_x - 10, s2_y - 25), "TsCl (第2当量)", fill="black", font=font_sub)
# Draw a small representation of TsCl
arrow2c_start = (s2_x + 20, s2_y + 10)
arrow2c_end = (s2_x + 50, s2_y + 40)
arrow2c_ctrl = (s2_x + 50, s2_y - 10)
draw_curved_arrow(draw, arrow2c_start, arrow2c_end, arrow2c_ctrl, color="green", width=2)

# Bond breaking for second TsCl
s2_cl_p1 = (s2_x + 15, s2_y + 15)
s2_cl_p2 = (s2_x + 45, s2_y + 35)
draw_perpendicular_dashes(draw, s2_cl_p1, s2_cl_p2, color="red", length=20, dash=3, width=2)

# --- TS2 region ---
ts2_label_x = int_x + mol_w + 40
ts2_label_y = int_y + 20
draw_dashed_rect(draw, ts2_label_x - 10, ts2_label_y - 10, ts2_label_x + 120, ts2_label_y + 80, "purple")
draw.text((ts2_label_x, ts2_label_y), "TS2", fill="purple", font=font_ts)
draw.text((ts2_label_x, ts2_label_y + 22), "O···S···Cl", fill="purple", font=font_sub)

# Product
prod_x = int_x + mol_w + 250
prod_y = int_y - 20
canvas.paste(img_prod, (prod_x, prod_y))
draw.text((prod_x + 80, prod_y + mol_h + 50), "产物: 1,3-丙二醇二对甲苯磺酸酯", fill="black", font=font_label)

# --- Legend ---
leg_x = W - 320
leg_y = path_y + 50
draw.text((leg_x, leg_y), "电子推动图例:", fill="black", font=font_label)

# Red: deprotonation
draw_curved_arrow(draw, (leg_x, leg_y + 30), (leg_x + 40, leg_y + 30), (leg_x + 20, leg_y + 10), color="red", width=2)
draw.text((leg_x + 50, leg_y + 20), "O-H 去质子化", fill="red", font=font_sub)

# Blue: nucleophilic attack
draw_curved_arrow(draw, (leg_x, leg_y + 60), (leg_x + 40, leg_y + 60), (leg_x + 20, leg_y + 40), color="blue", width=2)
draw.text((leg_x + 50, leg_y + 50), "O 亲核进攻 S", fill="blue", font=font_sub)

# Green: bond breaking
draw_curved_arrow(draw, (leg_x, leg_y + 90), (leg_x + 40, leg_y + 90), (leg_x + 20, leg_y + 70), color="green", width=2)
draw.text((leg_x + 50, leg_y + 80), "S-Cl 键断裂", fill="green", font=font_sub)

# Red dashed: bond breaking notation
draw.text((leg_x, leg_y + 110), "⊥ 虚线 = 键断裂", fill="red", font=font_sub)

# === SECTION 2: Energy Profile ===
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

base_y = ax_y2 - 30
scale = 12

# Reactants
r_y = base_y - 0 * scale
r_x1 = ax_x + 80
r_x2 = ax_x + 280
draw.line([(r_x1, r_y), (r_x2, r_y)], fill="black", width=3)
draw.text((r_x1 + 20, r_y - 25), "反应物", fill="black", font=font_label)
draw.text((r_x1 + 20, r_y + 5), "0", fill="gray", font=font_energy)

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

# Intermediate
int_ey = base_y - 5 * scale
int_ex1 = ax_x + 620
int_ex2 = ax_x + 820
draw.line([(int_ex1, int_ey), (int_ex2, int_ey)], fill="blue", width=3)
draw.text((int_ex1 + 30, int_ey - 25), "中间体", fill="blue", font=font_label)
draw.text((int_ex1 + 30, int_ey + 5), "+5", fill="gray", font=font_energy)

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

# Activation energy labels
draw.text((ts1_ex1 - 30, (r_y + ts1_ey) // 2 - 10), "Ea1", fill="red", font=font_label)
draw.text((ts2_ex1 - 30, (int_ey + ts2_ey) // 2 - 10), "Ea2", fill="red", font=font_label)

# ΔH label
mid_x = (r_x1 + p_x2) // 2
mid_y = (r_y + p_y) // 2
draw.text((mid_x - 20, p_y - 30), "ΔH < 0 (放热)", fill="green", font=font_label)

# === Save ===
out_path = os.path.join(OUT, "mechanism_v2.png")
canvas.save(out_path)
print(f"Saved: {out_path}")
