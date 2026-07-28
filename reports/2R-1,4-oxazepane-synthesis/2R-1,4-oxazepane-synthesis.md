---
title: "2-取代-1,4-氧氮杂环庚烷合成方案"
subtitle: "基于 Boc 保护策略的分子内 Williamson 醚合成法"
date: "2026-06-22"
author: "化学实验助手 xx"
---

# 目标化合物

**结构：** 2-R-1,4-oxazepane（2-取代-1,4-氧氮杂环庚烷）

**结构特征：**
- 七元饱和杂环（1,4-oxazepane 骨架）
- 2 位含手性中心（R 取代基）
- 氮原子位于 4 位，氧原子位于 1 位

**合成策略：** 三步法（Boc 保护 → KOtBu 关环 → 酸性脱保护）

---

# 起始底物的制备

## 底物结构

```
HO-CH(R)-CH\textsubscript{2}-NH-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br    (A)
```

## 制备方法

**原料：**
- 手性 2-氨基-1-丙醇（或对应手性 alpha-氨基醇）
- 1,3-二溴丙烷

**操作要点：**
- 氨基醇 **大过量**（5–10 当量）
- 1,3-二溴丙烷 **缓慢滴加**（注射泵，1 当量）
- 溶剂：CH\textsubscript{3}CN 或 DMF，K\textsubscript{2}CO\textsubscript{3} 或 Et\textsubscript{3}N 缚酸
- 温度：0 °C → 室温
- **原理：** 始终维持二溴丙烷低浓度，优先与大量存在的伯胺反应，避免过度双烷基化

---

# Step 1：Boc 保护氨基

## 反应方程式

```
HO-CH(R)-CH\textsubscript{2}-NH-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br  +  (Boc)\textsubscript{2}O
      (A)
  ↓
HO-CH(R)-CH\textsubscript{2}-N(Boc)-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br    (B)
```

## 操作条件

| 参数 | 条件 |
|------|------|
| 底物 (A) | 1.0 当量 |
| (Boc)\textsubscript{2}O | 1.2–1.5 当量 |
| 碱 | NaHCO\textsubscript{3} (2.0 当量) 或 Et\textsubscript{3}N (1.5 当量) |
| 溶剂 | MeCN / H\textsubscript{2}O (4:1, v/v) 或 DCM |
| 温度 | 0 °C → 室温 |
| 时间 | 2–4 小时 |

## 关键控制点

- **不用强碱**（NaH、NaOH），避免溴代烷发生消除或副反应
- NaHCO\textsubscript{3} 水溶液体系最温和，(Boc)\textsubscript{2}O 在水-有机混合溶剂中保护胺效果很好
- 反应结束直接分液，水相洗涤两次，有机相干燥浓缩
- Boc 产物极性下降，TLC 上跟原料明显分开，通常不用纯化即可下一步

## 预期收率

**90–95%**

---

# Step 2：KOtBu 分子内关环（Williamson 醚合成）

## 反应方程式

```
HO-CH(R)-CH\textsubscript{2}-N(Boc)-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br  +  KOtBu
      (B)
  ↓
      1,4-oxazepane-N-Boc    (C)
```

## 操作条件

| 参数 | 条件 |
|------|------|
| 底物 (B) | 1.0 当量 |
| KOtBu | 1.5 当量 |
| 溶剂 | 无水 THF |
| **底物浓度** | **0.005–0.01 M（高稀释，强制要求）** |
| 温度 | 0 °C 加碱，升至室温或 50–60 °C |
| 时间 | 2–6 小时 |

## 详细操作步骤

1. 底物 (B) 溶于 **200–500 mL 无水 THF**（每毫摩尔底物对应 100–200 mL 溶剂）
2. 冰浴，氮气保护
3. 一次性加入 KOtBu（固体，1.5 当量）
4. 0 °C 搅拌 30 分钟，撤冰浴，室温继续反应
5. TLC 监测（碘显或 UV），原料消失后停止
6. 冰浴下缓慢加入饱和 NH\textsubscript{4}Cl 淬灭
7. 乙酸乙酯萃取，饱和食盐水洗，Na\textsubscript{2}SO\textsubscript{4} 干燥
8. 浓缩，柱层析纯化（EtOAc/hexanes，通常 1:4 → 1:2）

## 关键控制点

### KOtBu 用量
- **1.0 当量** 用于去质子化醇 OH
- **0.5 当量** 过量补偿 KOtBu 在 THF 中部分被质子性杂质消耗

### 浓度控制（最关键）
- **必须 < 0.02 M**，否则分子间醚化占主导
- 如果不方便大量溶剂，可用 **注射泵** 把底物 (B) 的 THF 溶液（0.1 M）缓慢滴加到 0 °C 的 KOtBu/THF 中

### 温度控制
- 温度不要太高（> 60 °C），避免 E2 消除溴化氢
- 室温通常足够，必要时 50 °C 加热

## 副产物监控

| 副产物 | 来源 | 极性特征 |
|--------|------|---------|
| 消除产物（烯丙基醚） | E2 消除 HBr | 略低于目标产物 |
| 分子间二聚 | 浓度过高导致 | 略高于目标产物 |

## 预期收率

**55–70%**（七元环本身熵减大，此收率属正常范围）

---

# Step 3：Boc 脱保护

## 反应方程式

```
1,4-oxazepane-N-Boc  →  2-R-1,4-oxazepane（游离胺）
      (C)
```

## 操作条件

| 参数 | 条件 |
|------|------|
| 底物 (C) | 1.0 当量 |
| 脱保护试剂 | 4 M HCl in dioxane（5–10 当量）或 TFA/DCM (1:1, v/v) |
| 溶剂 | DCM（若用 TFA）或 dioxane（若用 HCl） |
| 温度 | 0 °C → 室温 |
| 时间 | 1–3 小时（HCl）；30 分钟–1 小时（TFA） |

## 详细操作步骤

1. 底物溶于 DCM
2. 冰浴下加 TFA（等量或 2 倍体积），或加 4 M HCl/dioxane（5–10 倍体积）
3. 0 °C 10 分钟，室温反应至 TLC 显示原料消失
4. 浓缩旋干（TFA 体系直接泵走；HCl 体系浓缩后处理）
5. 加 Et\textsubscript{2}O 或 EtOAc，用 **饱和 Na\textsubscript{2}CO\textsubscript{3} 或 NaOH** 调 pH > 10
6. 有机相萃取，干燥，浓缩
7. 若产物水溶性大，溶于 EtOAc，饱和 NaHCO\textsubscript{3} 洗至中性，然后快速柱层析

## 替代方案（更温和）

若对酸敏感（R 带敏感基团）：
- **Me\textsubscript{3}SiCl/MeOH** 低温脱 Boc
- **ZnBr\textsubscript{2}/DCM** 低温条件

**注意：** TFA 对 1,4-oxazepane 骨架完全稳定，常规条件下无需改用温和脱保护法。

## 预期收率

**90–95%**

---

# 总路线汇总

```
HO-CH(R)-CH\textsubscript{2}-NH-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br
        ↓ (Boc)\textsubscript{2}O, NaHCO\textsubscript{3}, MeCN/H\textsubscript{2}O
HO-CH(R)-CH\textsubscript{2}-N(Boc)-CH\textsubscript{2}-CH\textsubscript{2}-CH\textsubscript{2}-Br
        ↓ KOtBu (1.5 eq), THF, 0.01 M, rt
        1,4-oxazepane-N-Boc
        ↓ TFA/DCM, rt
        2-R-1,4-oxazepane
```

**三步总收率预期：45–60%**

---

# 条件对比：Boc/KOtBu vs NaH 路线

| 项目 | NaH 路线（游离胺） | Boc/KOtBu 路线 |
|------|-------------------|---------------|
| 操作安全 | 需无水无氧，NaH 易燃 | KOtBu 稳定，常规操作 |
| 步骤数 | 一步关环 | 三步 |
| 总收率 | 可能略高（省了两步损耗） | 略低，但可预测 |
| 放大友好度 | 一般（NaH 放热） | 好（KTBu 安全可控） |
| 官能团兼容性 | 苛刻 | 温和（对酯、酰胺等更友好） |

**结论：** 若后续还要在 R 位或环上引入其他敏感基团（酯、缩醛、硅醚等），**Boc 路线是更稳妥的起手式**。

---

# 立体化学说明

- 起始原料为 **手性 2-氨基-1-丙醇**（或对应手性 alpha-氨基醇）
- 2 位手性中心在 **Step 1 和 Step 2 中完全保留**
- SN2 反应发生在链的远端（CH\textsubscript{2}-Br），不涉及手性中心
- 最终产物构型与起始原料一致

---

# 试剂清单

| 试剂 | 用途 | 备注 |
|------|------|------|
| 手性 2-氨基-1-丙醇 | 起始原料 | 或对应手性 alpha-氨基醇 |
| 1,3-二溴丙烷 | 烷基化试剂 | 控制 1:1 当量 |
| (Boc)\textsubscript{2}O | 胺保护 | 1.2–1.5 当量 |
| NaHCO\textsubscript{3} | 缚酸剂 | 温和 |
| KOtBu | 关环碱 | 1.5 当量 |
| 无水 THF | 关环溶剂 | 需干燥 |
| TFA 或 4 M HCl/dioxane | 脱保护 | 室温即可 |
| EtOAc / hexanes | 柱层析 | 梯度洗脱 |

---

*文档生成时间：2026-06-22*
*合成方案基于 Boc 保护策略的分子内 Williamson 醚合成法*
