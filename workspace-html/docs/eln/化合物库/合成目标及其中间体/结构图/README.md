# 结构图目录

本目录用于存放化合物结构式图片。

## 文件命名规范

- 格式: `{化合物ID}_结构式.png`
- 示例: `INT-001_片段A_结构式.png`

## 缺失文件

以下文件被引用但尚未添加：

- [ ] `INT-001_片段A_结构式.png`
  - 引用位置: `../AZD7986_布瑞索卡替/INT-001_片段A.md`
  
- [ ] `INT-002_片段B_结构式.png`
  - 引用位置: `../AZD7986_布瑞索卡替/INT-002_片段B.md`

## 如何生成结构图

### 方法 1: ChemDraw
1. 在 ChemDraw 中绘制结构
2. 导出为 PNG 格式
3. 复制到此目录

### 方法 2: MarvinSketch
1. 免费在线工具: https://chemaxon.com/products/marvin
2. 绘制结构并导出图片

### 方法 3: Python (RDKit)
```python
from rdkit import Chem
from rdkit.Chem import Draw

mol = Chem.MolFromSmiles('CCO')  # 替换为实际 SMILES
Draw.MolToFile(mol, '结构式.png')
```

## 图片规格

- 格式: PNG
- 背景: 透明或白色
- 分辨率: 300 dpi 以上
- 尺寸: 宽度 200-400 像素