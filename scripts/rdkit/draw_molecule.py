#!/usr/bin/env python3
"""
draw_molecule.py - 用 RDKit 画单分子结构
需要: pip install rdkit
"""
from rdkit import Chem
from rdkit.Chem import Draw

def draw_smiles(smiles, filename, size=(400, 400), title=None):
    """从 SMILES 画结构图"""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        print(f"SMILES 解析失败: {smiles}")
        return
    
    # 生成 2D 坐标
    Chem.rdDepictor.Compute2DCoords(mol)
    
    # 画
    drawer = Draw.MolDraw2DCairo(size[0], size[1])
    opts = drawer.drawOptions()
    opts.bondLineWidth = 2.0
    opts.atomLabelFontSize = 14
    
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    
    with open(filename, 'wb') as f:
        f.write(drawer.GetDrawingText())
    print(f"已保存: {filename}")

# 示例：布洛芬
smiles_ibuprofen = "CC(C)Cc1ccc(C(C)C(=O)O)cc1"
draw_smiles(smiles_ibuprofen, "ibuprofen.png", title="Ibuprofen")

# 示例：阿司匹林
smiles_aspirin = "CC(=O)Oc1ccccc1C(=O)O"
draw_smiles(smiles_aspirin, "aspirin.png", title="Aspirin")

print("完成！")
