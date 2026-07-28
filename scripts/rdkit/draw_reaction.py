#!/usr/bin/env python3
"""
draw_reaction.py - 用 RDKit 画反应式
需要: pip install rdkit
"""
from rdkit import Chem
from rdkit.Chem import Draw, AllChem
from rdkit.Chem.Draw import rdMolDraw2D

def draw_reaction(smiles_reaction, filename="reaction.png", size=(800, 300)):
    """从反应 SMILES 画反应式
    格式: 反应物1.反应物2>>产物1.产物2
    例: CCO.O=C(O)C(F)(F)F>>CCOC(=O)C(F)(F)F
    """
    rxn = Chem.rdChemReactions.ReactionFromSmarts(smiles_reaction, useSmiles=True)
    if rxn is None:
        print(f"反应解析失败: {smiles_reaction}")
        return
    
    drawer = Draw.MolDraw2DCairo(size[0], size[1])
    drawer.DrawReaction(rxn)
    drawer.FinishDrawing()
    
    with open(filename, 'wb') as f:
        f.write(drawer.GetDrawingText())
    print(f"已保存: {filename}")

# 示例 1：酯化反应
reaction1 = "CCO.O=C(O)C(F)(F)F>>CCOC(=O)C(F)(F)F"
draw_reaction(reaction1, "esterification.png")

# 示例 2：Diels-Alder
reaction2 = "C1=CC=CC=C1.C=C(C)C=C>>C1CC2CCC(C1)C2"
draw_reaction(reaction2, "diels_alder.png", size=(900, 350))

print("反应式画完！")
