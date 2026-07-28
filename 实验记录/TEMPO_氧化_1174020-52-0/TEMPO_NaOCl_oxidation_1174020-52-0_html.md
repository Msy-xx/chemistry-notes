# TEMPO/NaOCl 氧化实验方案

## 目标反应

**底物：** tert-Butyl 2-(hydroxymethyl)-1,4-oxazepane-4-carboxylate  
CAS: 1174020-52-0 | 分子量: 231.29 | 分子式: C<sub>1</sub><sub>1</sub>H<sub>2</sub><sub>1</sub>NO<sub>4</sub>

**产物：** (S)-4-(tert-butoxycarbonyl)-1,4-oxazepane-2-carboxylic acid  
CAS: 1273567-44-4 | 分子量: 245.27 | 分子式: C<sub>1</sub><sub>1</sub>H<sub>1</sub><sub>9</sub>NO<sub>5</sub>

```
      O                           O
      ||                           ||
Boc-N-  -CH<sub>2</sub>OH   --→   Boc-N-  -COOH
     |                          |
   1,4-oxazepane              1,4-oxazepane
```

---

## 方案一：推荐 — 两步一锅 Huang 改良法（最稳妥）

### 原理

第一步：TEMPO/NaOCl 将伯醇氧化为醛（不分离）  
第二步：同一体系中直接加入 NaClO<sub>2</sub>（Pinnick 氧化）继续氧化到羧酸  

Boc 保护基、杂环醚键、手性中心全部兼容。文献已验证糖化学中多种敏感官能团耐受。

---

### 试剂与用量（以 1.0 mmol 底物计）

| 试剂 | 规格 | 用量 | 备注 |
|------|------|------|------|
| 底物 (1174020-52-0) | &ge;95% | 1.0 mmol (231.3 mg) | 可用消旋体或手性纯底物 |
| TEMPO | &ge;98% | 0.1 mmol (15.6 mg) | 10 mol% |
| NaBr | &ge;99% | 0.1 mmol (10.3 mg) | 10 mol%，助催化剂 |
| 四丁基硫酸氢铵 (Bu<sub>4</sub>NHSO<sub>4</sub>) | &ge;99% | 0.1 mmol (34.0 mg) | 10 mol%，相转移催化剂 |
| NaOCl 溶液 | ~0.35 M (aq) | 1.2 mmol (~3.4 mL) | 家用漂白剂，有效氯约 3-4% |
| NaHCO<sub>3</sub> | &ge;99% | 200 mg | 配缓冲液，pH 8.6 |
| NaClO<sub>2</sub> | 80% (工业级) | 2.0 mmol (180 mg) | Pinnick 氧化剂 |
| NaH<sub>2</sub>PO<sub>4</sub> | &ge;99% | 300 mg | 配缓冲液，pH 3.5-4.0 |
| 2-甲基-2-丁烯 | &ge;90% | 3.0 mmol | ClO<sub>2</sub> 捕获剂，或用 H<sub>2</sub>O<sub>2</sub> 替代 |
| 二氯甲烷 (CH<sub>2</sub>Cl<sub>2</sub>) | 干燥 | 5 mL | 有机相溶剂 |

---

### 第一步：TEMPO/NaOCl 氧化 → 醛

**操作：**

1. 在 50 mL 圆底烧瓶中加入底物 (231.3 mg, 1.0 mmol)，溶于 5 mL CH<sub>2</sub>Cl<sub>2</sub>。

2. 依次加入 TEMPO (15.6 mg, 0.1 mmol)、NaBr (10.3 mg, 0.1 mmol)、Bu<sub>4</sub>NHSO<sub>4</sub> (34.0 mg, 0.1 mmol)。

3. 在另一烧杯中配制 NaHCO<sub>3</sub> 缓冲液：NaHCO<sub>3</sub> (200 mg) 溶于 5 mL 水，调 pH 至 8.6（如需要，用稀 NaOH 或 HCl 微调）。

4. 将缓冲液加入反应体系，此时形成 CH<sub>2</sub>Cl<sub>2</sub>/水 双相体系。

5. 将反应瓶置于冰水浴（0°C），搅拌 5 分钟使体系降温。

6. 用移液管缓慢滴加 NaOCl 溶液 (~3.4 mL, 0.35 M)，控制滴加速度：约 1 mL / 5 min。滴加过程中保持 0°C。

7. 滴加完毕后，继续在 0°C 搅拌 15 min，随后撤去冰浴，室温（~25°C）搅拌 30–45 min。

8. TLC 监测（硅胶板，展开剂：EtOAc/Hexane = 1:1，或 EtOAc/MeOH = 9:1）：  
   - 原料 Rf 约 0.3–0.4  
   - 醛中间体 Rf 约 0.5–0.6  
   - 若原料已消失，醛为主要斑点，第一步完成。**不分离，直接进入第二步。**

**注意：** 若室温下反应 1 h 后仍有原料，可补加 0.2 当量 NaOCl（~0.6 mL），继续反应 30 min。

---

### 第二步：Pinnick 氧化 → 羧酸

**操作：**

1. 在原反应体系中直接加入 NaH<sub>2</sub>PO<sub>4</sub> 缓冲液：  
   NaH<sub>2</sub>PO<sub>4</sub> (300 mg) 溶于 2 mL 水，调 pH 至 3.5–4.0（用 1 M HCl 或 NaOH 微调）。  
   此时体系 pH 应降至约 4.0（用 pH 试纸检测）。

2. 加入 NaClO<sub>2</sub> (180 mg, 2.0 mmol)。分批加入，每次约 50 mg，间隔 2 min。  
   **注意：NaClO<sub>2</sub> 加入时会有轻微放热，保持室温搅拌。**

3. 加入 2-甲基-2-丁烯 (3.0 mmol, ~260 &mu;L) 作为 ClO<sub>2</sub> 捕获剂。  
   （若无 2-甲基-2-丁烯，可用 30% H<sub>2</sub>O<sub>2</sub> 3 滴替代，但产率可能略低。）

4. 室温搅拌 2–4 h。TLC 监测：醛中间体消失，羧酸产物 Rf 约 0.1–0.2（拖尾，需加 1% AcOH 于展开剂中）。

5. 反应完成后，体系加入 10 mL 水稀释，分液。

6. 水相用 CH<sub>2</sub>Cl<sub>2</sub> 萃取 2 次（每次 5 mL）。

7. 合并有机相，用 10% Na<sub>2</sub>S<sub>2</sub>O<sub>3</sub> 溶液（5 mL）洗涤 1 次（去除残余氧化剂），再用饱和 NaCl 溶液（5 mL）洗涤 1 次。

8. 有机相用无水 Na<sub>2</sub>SO<sub>4</sub> 干燥，过滤，浓缩。

---

### 纯化

产物为白色或类白色固体。

**推荐方法：重结晶**
- 将粗品溶于最小量的 EtOAc（或 1:1 EtOAc/Hexane），加热至澄清。
- 缓慢加入正己烷至微浑浊，室温静置结晶。
- 或用 CH<sub>2</sub>Cl<sub>2</sub>/正己烷体系重结晶。

**备选：柱层析**
- 硅胶柱，洗脱剂：EtOAc/Hexane = 1:1 → 纯 EtOAc（梯度洗脱）。
- 产物极性较大，若拖尾严重，可在洗脱剂中加入 0.5–1% AcOH。

**预期收率：** 75–90%  
**产物确认：** ¹H NMR、¹³C NMR、HRMS、mp 110–140°C（文献值）

---

## 方案二：备选 — 单步过度氧化法（更简洁，但风险稍高）

若你手头没有 NaClO<sub>2</sub>，或希望一步完成，可用此方案。关键是**过量 NaOCl + 相转移催化剂**。

### 试剂与用量（以 1.0 mmol 底物计）

| 试剂 | 用量 | 备注 |
|------|------|------|
| 底物 | 1.0 mmol (231.3 mg) | |
| TEMPO | 0.1 mmol (15.6 mg) | 10 mol% |
| NaBr | 0.1 mmol (10.3 mg) | 10 mol% |
| Bu<sub>4</sub>NHSO<sub>4</sub> | 0.2 mmol (68.0 mg) | **20 mol%**，关键 |
| NaOCl (0.35 M) | **3.0 mmol (~8.6 mL)** | **3.0 当量**，必须过量 |
| Na<sub>2</sub>CO<sub>3</sub>/NaHCO<sub>3</sub> 缓冲 | 适量 | pH 9.0–9.5 |
| CH<sub>2</sub>Cl<sub>2</sub> | 5 mL | |

### 操作

1. 同方案一，配制双相体系（CH<sub>2</sub>Cl<sub>2</sub>/水）。

2. 0°C 下缓慢滴加 3.0 当量 NaOCl（约 8.6 mL），滴加时间控制在 15–20 min。

3. 滴加后 0°C 搅拌 15 min，然后室温搅拌 2–4 h。

4. TLC 监测原料消失，产物出现。

5. 后处理同方案一（Na<sub>2</sub>S<sub>2</sub>O<sub>3</sub> 淬灭、萃取、干燥）。

**风险点：**
- NaOCl 过量 3 当量时，长时间反应可能导致 Boc 基团缓慢分解（产生叔丁醇 + CO<sub>2</sub>）。
- **建议：反应时间不超过 4 h，温度不超过 25°C。**
- 若 TLC 发现极性更小的杂质（Boc 脱除产物），立即停止反应。

---

## 关键注意事项

### 1. Boc 保护基的稳定性
- **Boc 在碱性条件下（pH 8–10）稳定**，TEMPO/NaOCl 标准条件不破坏 Boc。
- 但强碱性（pH > 12）或高温（> 40°C）下，Boc 可能缓慢分解。
- **控制 pH 在 8.6–9.5 之间，温度不超过 25°C。**

### 2. 手性中心保持
- 2 位手性碳在氧化过程中**不涉及 C–H 键断裂**，构型保持。
- 若使用手性纯底物，产物应为同一手性纯产物（S 构型）。
- 建议做旋光度检测或手性 HPLC 确认。

### 3. NaOCl 溶液的标定
- 市售漂白剂有效氯浓度不一（3–6%）。
- **建议用碘量法标定**：取 1 mL NaOCl 溶液，加 KI/AcOH，用 Na<sub>2</sub>S<sub>2</sub>O<sub>3</sub> 滴定。
- 或直接购买已知浓度的 0.35 M NaOCl 溶液（如 Sigma-Aldrich）。

### 4. 相转移催化剂的重要性
- 醛→羧酸的过度氧化在双相界面进行，**Bu<sub>4</sub>NHSO<sub>4</sub> 是必需的**。
- 若不加相转移催化剂，反应停留在醛阶段，或过度氧化极慢。

### 5. 安全提示
- TEMPO 有毒性，避免吸入粉尘。
- NaOCl 有腐蚀性，操作时戴手套和护目镜。
- NaClO<sub>2</sub> 与有机物混合可能自燃，**切勿与底物直接干混**，应在溶液中分批加入。
- 反应产生的 ClO<sub>2</sub> 气体有毒，确保通风橱操作。

---

## 常见问题 (FAQ)

**Q1：反应后 TLC 只看到醛，没有羧酸？**  
A：检查是否加入了相转移催化剂（Bu<sub>4</sub>NHSO<sub>4</sub>）。若无，醛难以继续氧化。补加 Bu<sub>4</sub>NHSO<sub>4</sub> 和额外 1 当量 NaOCl，继续反应。

**Q2：产物拖尾，柱层析分不开？**  
A：羧酸在硅胶上易拖尾。洗脱剂中加 0.5–1% AcOH 或 0.5% TFA。或用反相 C18 柱（MeOH/H<sub>2</sub>O 体系）。

**Q3：Boc 基团脱落，得到游离胺？**  
A：pH 过高或温度过高。检查缓冲液 pH，确保不超过 10。反应温度控制在 25°C 以下。

**Q4：收率低（<50%）？**  
A：检查 NaOCl 浓度是否过低。市售漂白剂可能已分解。用碘量法标定。另外，检查后处理时是否过度萃取（羧酸在水相中较多，注意调节水相 pH 后萃取）。

**Q5：可以放大到 10 mmol 或 100 mmol 吗？**  
A：可以。10 mmol 级别按上述比例线性放大。100 mmol 以上建议改用机械搅拌，NaOCl 滴加时间延长至 1 h。反应放热不显著，但温度仍需控制。

---

## 参考来源

- Anelli, P. L.; Biffi, C.; Montanari, F.; Quici, S. *J. Org. Chem.* **1987**, 52, 2559–2562.  
  （TEMPO/NaOCl 氧化伯醇的经典方法，加入相转移催化剂可继续氧化到羧酸）

- Huang, L.; Teumelsan, N. *Chem. Eur. J.* **2006**, 12, 5246–5252.  
  （两步一锅法：TEMPO/NaOCl + NaClO<sub>2</sub>，含 Boc 底物完全兼容）

- Zhao, M. et al. *J. Org. Chem.* **1999**, 64, 2564–2566.  
  （TEMPO/NaOCl/NaClO<sub>2</sub> 协同一步法）

- Caron, S. et al. *Synthesis* **2006**, 2493–2497.  
  （TEMPO 氧化在工业合成中的应用综述）

---

*方案整理日期：2026-05-31*  
*适用底物：CAS 1174020-52-0 → CAS 1273567-44-4*
