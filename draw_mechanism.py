#!/usr/bin/env python3
"""Draw reaction mechanism diagram in 2x2 grid layout."""

from rdkit import Chem
from rdkit.Chem import rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D
from PIL import Image, ImageDraw, ImageFont
import os

rdDepictor.SetPreferCoordGen(True)
OUT = "/root/.openclaw/workspace/reaction"
os.makedirs(OUT, exist_ok=True)

# Font setup
FONT_CN_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FONT_CN_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def load_font(size, bold=False):
    try:
        if bold:
            return ImageFont.truetype(FONT_CN_B, size)
        return ImageFont.truetype(FONT_CN_R, size)
    except:
        return ImageFont.load_default()

font_title = load_font(28, True)
font_step = load_font(20, True)
font_label = load_font(16)
font_cond = load_font(14)
font_arrow = load_font(18, True)

def draw_mol(smiles, width=400, height=250):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return None
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(width, height)
    opts = drawer.drawOptions()
    opts.padding = 0.10
    opts.atomLabelFontSize = 14
    opts.bondLineWidth = 3
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    from io import BytesIO
    return Image.open(BytesIO(drawer.GetDrawingText()))

# --- Define molecules for each step ---
steps = [
    {
        "title": "Step 1: 去质子化（第一羟基）",
        "left": ("OCCCO", "1,3-丙二醇"),
        "reagent": "Et3N (2.5 eq)",
        "arrow_label": "−H⁺",
        "right": ("OCCC[O-]", "单烷氧负离子"),
        "byproduct": "Et3NH⁺",
    },
    {
        "title": "Step 2: 亲核取代（第一Ts保护）",
        "left": ("OCCC[O-]", "单烷氧负离子"),
        "reagent": "TsCl",
        "arrow_label": "SN2",
        "right": ("O=S(=O)(c1ccc(C)cc1)OCCCO", "单Ts产物"),
        "byproduct": "Cl⁻",
    },
    {
        "title": "Step 3: 去质子化（第二羟基）",
        "left": ("O=S(=O)(c1ccc(C)cc1)OCCCO", "单Ts产物"),
        "reagent": "Et3N",
        "arrow_label": "−H⁺",
        "right": ("O=S(=O)(c1ccc(C)cc1)OCCC[O-]", "单Ts-烷氧负离子"),
        "byproduct": "Et3NH⁺",
    },
    {
        "title": "Step 4: 亲核取代（第二Ts保护）",
        "left": ("O=S(=O)(c1ccc(C)cc1)OCCC[O-]", "单Ts-烷氧负离子"),
        "reagent": "TsCl",
        "arrow_label": "SN2",
        "right": ("Cc1ccc(S(=O)(=O)OCCCOS(=O)(=O)c2ccc(C)cc2)cc1", "最终产物"),
        "byproduct": "Cl⁻",
    },
]

# --- Build canvas ---
PANEL_W = 900
PANEL_H = 420
MARGIN = 30
CANVAS_W = PANEL_W * 2 + MARGIN * 3
CANVAS_H = 60 + PANEL_H * 2 + MARGIN * 3 + 20

canvas = Image.new("RGB", (CANVAS_W, CANVAS_H), "white")
draw = ImageDraw.Draw(canvas)

# Title
title = "1,3-丙二醇二对甲苯磺酰化反应机理"
tb = draw.textbbox((0, 0), title, font=font_title)
tw = tb[2] - tb[0]
draw.text(((CANVAS_W - tw) // 2, 15), title, fill="black", font=font_title)

# Draw each panel
for idx, step in enumerate(steps):
    row = idx // 2
    col = idx % 2
    px = MARGIN + col * (PANEL_W + MARGIN)
    py = 60 + MARGIN + row * (PANEL_H + MARGIN)

    # Panel border
    draw.rectangle([px, py, px + PANEL_W, py + PANEL_H], outline="#333333", width=2)

    # Title
    draw.text((px + 15, py + 12), step["title"], fill="black", font=font_step)

    # Draw structures
    left_img = draw_mol(step["left"][0], 340, 220)
    right_img = draw_mol(step["right"][0], 340, 220)

    img_y = py + 55
    arrow_y = img_y + 90
    struct_top = img_y + 20

    # Left structure
    if left_img:
        canvas.paste(left_img, (px + 20, struct_top))
    left_label = step["left"][1]
    lb = draw.textbbox((0, 0), left_label, font=font_label)
    lw = lb[2] - lb[0]
    draw.text((px + 20 + (340 - lw)//2, struct_top + 230), left_label, fill="#333333", font=font_label)

    # Reagent above arrow
    reagent = step["reagent"]
    rb = draw.textbbox((0, 0), reagent, font=font_cond)
    rw = rb[2] - rb[0]
    draw.text((px + PANEL_W//2 - rw//2, arrow_y - 50), reagent, fill="#0066cc", font=font_cond)

    # Arrow (centered)
    arrow_x1 = px + 360
    arrow_x2 = px + PANEL_W - 40
    arrow_mid_y = arrow_y
    # Arrow line
    draw.line([(arrow_x1, arrow_mid_y), (arrow_x2 - 25, arrow_mid_y)], fill="black", width=3)
    # Arrowhead
    draw.polygon([(arrow_x2 - 25, arrow_mid_y - 10), (arrow_x2, arrow_mid_y), (arrow_x2 - 25, arrow_mid_y + 10)], fill="black")
    # Arrow label
    al = step["arrow_label"]
    alb = draw.textbbox((0, 0), al, font=font_arrow)
    alw = alb[2] - alb[0]
    draw.text((px + PANEL_W//2 - alw//2, arrow_mid_y + 12), al, fill="#cc0000", font=font_arrow)

    # Right structure
    right_x = px + PANEL_W - 360 - 20
    if right_img:
        canvas.paste(right_img, (right_x, struct_top))
    right_label = step["right"][1]
    rb = draw.textbbox((0, 0), right_label, font=font_label)
    rw = rb[2] - rb[0]
    draw.text((right_x + (340 - rw)//2, struct_top + 230), right_label, fill="#333333", font=font_label)

    # Byproduct below right
    bp = step["byproduct"]
    bpb = draw.textbbox((0, 0), bp, font=font_cond)
    bw = bpb[2] - bpb[0]
    draw.text((right_x + (340 - bw)//2, struct_top + 255), f"+ {bp}", fill="#666666", font=font_cond)

# Save
out_path = os.path.join(OUT, "mechanism.png")
canvas.save(out_path)
print(f"Saved: {out_path}")
