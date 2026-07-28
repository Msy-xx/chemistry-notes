---
name: chemistry-lab-report
description: 根据实验数据生成化学实验记录 HTML 文件。输出格式严格遵循化学实验记录本标准模板，包含实验编号、所属项目、实验目的、实验日期、反应条件（试剂表格）、实验步骤与现象、结果与分析、备注等字段。当用户需要生成化学实验记录、实验报告、实验记录单、或提到"实验记录本"、"lab report"、"chemistry experiment"时使用。支持单条记录和完整记录本两种输出模式。
---

# 化学实验记录生成器

根据 JSON 数据生成标准化学实验记录 HTML 文件。

## 输出格式

HTML 输出包含以下字段：

- **实验编号** (title) - 如 EXP-2024-001
- **所属项目** (project) - 项目归属
- **实验目的** (purpose) - 实验目标描述
- **实验日期** (date) - 日期格式
- **反应条件** (reagents) - 表格：名称、用途、CAS号、批号、分子量、当量、投料量、来源、备注
- **实验步骤与现象** (steps) - 表格：步骤、操作内容、观察现象
- **结果与分析** (results) - 产率、纯度、结论
- **备注** (notes) - 额外信息

## 数据输入格式

JSON 格式示例：

```json
{
  "title": "EXP-2024-001",
  "project": "化合物A合成",
  "purpose": "通过 Suzuki 偶联反应合成目标化合物",
  "date": "2024-03-15",
  "reagents": [
    {
      "name": "4-溴苯甲酸",
      "use": "底物",
      "cas": "586-75-4",
      "batch": "B20240301",
      "mw": "201.04",
      "eq": "1.0",
      "amount": "500 mg",
      "source": "Sigma-Aldrich",
      "note": "白色固体"
    }
  ],
  "steps": [
    {
      "num": "1",
      "action": "将 4-溴苯甲酸加入反应瓶",
      "observation": "白色固体逐渐溶解"
    }
  ],
  "results": "产率 85%，纯度 >95%",
  "notes": "反应温度需严格控制"
}
```

多条记录时使用数组格式。

## 使用方式

### 1. 生成单条记录

```bash
python scripts/generate_lab_report.py input.json output.html
```

### 2. 生成完整记录本

```bash
python scripts/generate_lab_report.py input.json output.html --notebook
```

### 3. 在对话中直接使用

用户直接提供实验数据时，将数据转换为 JSON 格式，调用脚本生成 HTML 文件。生成的文件可直接在浏览器中打开查看。

## 模板资产

`assets/lab-notebook.html` 包含完整的可编辑实验记录本前端模板，包含：
- 记录列表页面（按项目筛选）
- 记录详情页面
- 新建/编辑实验记录表单（含试剂表格和步骤表格）
- 数据通过 localStorage 在浏览器本地存储

此模板可用于本地长期管理实验记录，无需后端服务器。
