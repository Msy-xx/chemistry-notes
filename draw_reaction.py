#!/usr/bin/env python3
"""Draw reaction scheme: 1,3-propanediol + TsCl → ditosylate"""

from rdkit import Chem
from rdkit.Chem import rdDepictor, Draw
from rdkit.Chem.Draw import rdMolDraw2D
import os

rdDepictor.SetPreferCoordGen(True)

OUT = "/root/.openclaw/workspace/reaction"
os.makedirs(OUT, exist_ok=True)

# SMILES
substrate1 = "OCCCO"  # 1,3-propanediol
substrate2 = "CC1=CC=C(S(=O)(Cl)=O)C=C1"  # p-toluenesulfonyl chloride
product = "O=S(OCCCOS(=O)(C1=CC=C(C)C=C1)=O)(C2=CC=C(C)C=C2)=O"  # ditosylate

def draw_mol(smiles, name, width=600, height=400):
    mol = Chem.MolFromSmiles(smiles)
    rdDepictor.Compute2DCoords(mol)
    drawer = rdMolDraw2D.MolDraw2DCairo(width, height)
    opts = drawer.drawOptions()
    opts.padding = 0.15
    opts.atomLabelFontSize = 18
    opts.bondLineWidth = 4
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    path = os.path.join(OUT, f"{name}.png")
    with open(path, "wb") as f:
        f.write(drawer.GetDrawingText())
    print(f"Saved: {path}")
    return path

draw_mol(substrate1, "substrate1", 500, 350)
draw_mol(substrate2, "substrate2", 500, 350)
draw_mol(product, "product", 700, 450)

# Draw combined reaction scheme
from PIL import Image, ImageDraw, ImageFont

s1 = Image.open(os.path.join(OUT, "substrate1.png"))
s2 = Image.open(os.path.join(OUT, "substrate2.png"))
prod = Image.open(os.path.join(OUT, "product.png"))

# Create wide canvas
total_w = s1.width + s2.width + prod.width + 400
total_h = max(s1.height, s2.height, prod.height) + 200
canvas = Image.new("RGB", (total_w, total_h), "white")
draw = ImageDraw.Draw(canvas)

# Try to load a font, fallback to default
try:
    font = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 28)
    small = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 20)
except Exception as e:
    print(f"Font load failed: {e}, using default")
    font = ImageFont.load_default()
    small = font

x = 50
# Label substrate1
draw.text((x, 20), "底物1: 1,3-丙二醇 (1.0 eq)", fill="black", font=font)
canvas.paste(s1, (x, 70))
x += s1.width + 50

# Plus sign
draw.text((x + 20, 180), "+", fill="black", font=font)
x += 100

# Label substrate2
draw.text((x, 20), "底物2: 对甲苯磺酰氯 (2.4 eq)", fill="black", font=font)
canvas.paste(s2, (x, 70))
x += s2.width + 50

# Arrow with conditions
arrow_y = 200
arrow_x = x + 30
# Draw arrow
draw.polygon([(arrow_x, arrow_y-10), (arrow_x+80, arrow_y), (arrow_x, arrow_y+10)], fill="black")
draw.line([(arrow_x-40, arrow_y), (arrow_x+80, arrow_y)], fill="black", width=4)
# Conditions
draw.text((arrow_x-40, arrow_y-45), "Et3N (2.5 eq)", fill="black", font=small)
draw.text((arrow_x-20, arrow_y+25), "DCM", fill="black", font=small)

x += 180

# Label product
draw.text((x, 20), "产物: 1,3-丙二醇二对甲苯磺酸酯", fill="black", font=font)
canvas.paste(prod, (x, 70))

scheme_path = os.path.join(OUT, "reaction_scheme.png")
canvas.save(scheme_path)
print(f"Saved scheme: {scheme_path}")
