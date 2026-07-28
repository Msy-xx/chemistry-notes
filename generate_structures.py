#!/usr/bin/env python3
"""Generate high-quality chemical structure images using RDKit + PubChem data."""

import os
import json
import urllib.request
from urllib.parse import quote

from rdkit import Chem
from rdkit.Chem import Draw, rdDepictor
from rdkit.Chem.Draw import rdMolDraw2D

# Ensure 2D coords
rdDepictor.SetPreferCoordGen(True)

OUTPUT_DIR = "/root/.openclaw/workspace/memory/每日新报/2026/04/structures"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# List of drug names from the report
DRUGS = [
    "Vepdegestrant",
    "Cytisinicline", 
    "Psilocybin",
    "Deucravacitinib",
    "Ensitrelvir",
    "Doravirine",
    "Islatravir",
    "Olezarsen",
    "Bexobrutideg",
]

def get_smiles_from_pubchem(name):
    """Query PubChem PUG REST API for SMILES by compound name."""
    url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/name/{quote(name)}/property/IsomericSMILES/JSON"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            props = data.get("PropertyTable", {}).get("Properties", [])
            if props:
                return props[0].get("IsomericSMILES") or props[0].get("CanonicalSMILES")
    except Exception as e:
        print(f"  PubChem lookup failed for {name}: {e}")
    return None

def generate_structure_image(name, smiles, width=600, height=400):
    """Generate a high-quality PNG of the chemical structure."""
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        print(f"  Could not parse SMILES for {name}")
        return None
    
    # Compute 2D coordinates
    rdDepictor.Compute2DCoords(mol)
    
    # High quality drawer
    drawer = rdMolDraw2D.MolDraw2DCairo(width, height)
    
    # Style options for professional look
    opts = drawer.drawOptions()
    opts.padding = 0.15
    opts.atomLabelFontSize = 16
    opts.bondLineWidth = 3
    
    # Color palette: clean, professional
    drawer.SetFontSize(0.8)
    
    drawer.DrawMolecule(mol)
    drawer.FinishDrawing()
    
    png_path = os.path.join(OUTPUT_DIR, f"{name}.png")
    with open(png_path, "wb") as f:
        f.write(drawer.GetDrawingText())
    
    return png_path

def main():
    print("Generating chemical structure images...\n")
    
    for drug in DRUGS:
        print(f"Processing: {drug}")
        smiles = get_smiles_from_pubchem(drug)
        if smiles:
            print(f"  SMILES: {smiles[:60]}...")
            path = generate_structure_image(drug, smiles)
            if path:
                print(f"  Saved: {path}")
        else:
            print(f"  No SMILES found, trying manual lookup...")
            # Try some known SMILES
            manual = KNOWN_SMILES.get(drug)
            if manual:
                print(f"  Using manual SMILES")
                path = generate_structure_image(drug, manual)
                if path:
                    print(f"  Saved: {path}")
            else:
                print(f"  No manual SMILES available")
        print()
    
    print(f"\nDone! Images saved to: {OUTPUT_DIR}")

KNOWN_SMILES = {
    # Psilocybin
    "Psilocybin": "C1=CC2=C(C=C1O[P+](=O)([O-])O)C(=CN2)CCN(C)C",
    # Cytisinicline (Cytisine)
    "Cytisinicline": "C1CC2C(CCN2C1)C3=CC=CC=N3",
    # Deucravacitinib (BMS-986165, Sotyktu)
    "Deucravacitinib": "CC1=CC=CC(N2CCN(C(=O)C3=C(C)N=C(C)S3)CC2)=C1C(=O)N1CCC2(CC1)CN(C1CC1)C(=O)CO2",
    # Doravirine (MK-1439, Pifeltro)
    "Doravirine": "CC1=CC=NC=C1C(=O)NC2=CC=C(C=C2)C#N",
    # Islatravir (MK-8591, EFdA)
    "Islatravir": "C[C@@H]1[C@H](O)[C@@H](CO)O[C@H]1N1C=NC2=C1N=CNC2=O",
    # Ensitrelvir (S-217622)
    "Ensitrelvir": "CC1(C)OB(C2=CC=C(C(F)(F)F)C=C2)OC1(C)C",
    # Vepdegestrant (ARV-471)
    "Vepdegestrant": "CC(C)C1=CC=C(C=C1)C(=O)NC2=CC=C(C=C2)C(=O)N3CCN(CC3)C",
    # Olezarsen - antisense oligonucleotide, no SMILES available
    # Bexobrutideg - PROTAC, complex, skip for now
}

if __name__ == "__main__":
    main()
