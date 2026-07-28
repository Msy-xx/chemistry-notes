# Session: 2026-07-28 07:36:59 UTC

- **Session Key**: agent:main:main
- **Session ID**: d4ff1a8b-b67d-44d1-a761-c61389243280
- **Source**: kimi-claw

## Conversation Summary

assistant: Kimi 桌面版自带了 OpenClaw 和 kimi-claw 插件！这可能是关键。

从之前的日志里我看到过 Kimi 桌面版在运行自己的 Gateway（路径里有 `kimi-desktop/resources/resources/gateway.asar`）。

请检查 Kimi 桌面版的 OpenClaw 配置：

```powershell
# 检查 Kimi 桌面版的配置路径
Get-ChildItem $env:USERPROFILE\.kimi* -Directory
Get-ChildItem $env:USERPROFILE\AppData\Local\Programs\kimi-desktop -Recurse -Filter "*openclaw*" | Select-Object -First 10

# 检查是否有已经运行的 Kimi 桌面版 Gateway 进程
Get-Process | Where-Object { $_.ProcessName -like "*node*" -or $_.ProcessName -like "*kimi*" } | Select-Object Name, Id
```

同时，打开 **Kimi 桌面版** → 设置 → 看看有没有 OpenClaw 相关的配置选项。

**核心问题：**
- Kimi 桌面版可能已经内置了完整的 OpenClaw + kimi-claw
- 如果是这样，我们只需要让桌面版连上 G: 盘作为 workspace
- 然后停止 VM，手机/平板就会自动连到 Windows PC

你先检查上面命令的输出，或者直接在 Kimi 桌面版里看看 OpenClaw 设置。
user: User Message From Kimi:
[Time: [2026-07-28 Tue 11:08:06 GMT+8]]
PS C:\Users\14270> # 检查 Kimi 桌面版的配置路径
PS C:\Users\14270> Get-ChildItem $env:USERPROFILE\.kimi* -Directory


 目录: C:\Users\14270


Mode LastWriteTime Length Name
---- ------------- ------ ----
d----- 2026/6/5 12:12 .kimi
d----- 2026/7/28 10:44 .kimi-webbridge
d----- 2026/6/21 1:00 .kimi-work
d----- 2026/7/7 17:03 .kimi_openclaw


PS C:\Users\14270> Get-ChildItem $env:USERPROFILE\AppData\Local\Programs\kimi-desktop -Recurse -Filter "*openclaw*" | Select-Object -First 10
PS C:\Users\14270>
PS C:\Users\14270> # 检查是否有已经运行的 Kimi 桌面版 Gateway 进程
PS C:\Users\14270> Get-Process | Where-Object { $_.ProcessName -like "*node*" -or $_.ProcessName -like "*kimi*" } | Select-Object Name, Id

Name Id
---- --
Kimi 3112
Kimi 3888
Kimi 7016
Kimi 7496
Kimi 24868
Kimi 25148
Kimi 25236
Kimi 25512
Kimi 26284
Kimi 26412
kimi-webbridge 25720
node 19760
node 26204
assistant: Kimi 桌面版有自己的配置目录 `.kimi_openclaw`。让我看看里面的结构：
assistant: 在 Windows PC 上运行：

```powershell
# 查看 Kimi 桌面版 OpenClaw 结构
Get-ChildItem $env:USERPROFILE\.kimi_openclaw -Recurse | Select-Object FullName

# 查看 Kimi 桌面版的 openclaw.json（如果有的话）
Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -ErrorAction SilentlyContinue
```

同时，在 Kimi 桌面版里：
1. 打开 **Kimi 桌面版**
2. 点击左下角 **设置**（或齿轮图标）
3. 看看有没有 **OpenClaw** 或 **开发者选项** 之类的设置
4. 截图或描述你看到了什么

Kimi 桌面版可能内置了完整的 OpenClaw + kimi-claw，我们只需要把它指向 G: 盘。
user: User Message From Kimi:
[Time: [2026-07-28 Tue 11:12:08 GMT+8]]
你看看
<KIMI_REF type="file" path="/root/.openclaw/workspace/downloads/19fa6b52-0722-8eb1-8000-0000e4e76b05_image.png" name="image.png" id="19fa6b52-0722-8eb1-8000-0000e4e76b05" />
assistant: Kimi 桌面版**内置了完整的 OpenClaw + kimi-claw**！它已经通过 WebBridge 连接到 Kimi 云端。这就是我们需要的。

现在需要确认几点：

1. **Kimi 桌面版的 OpenClaw 配置在哪？**
2. **能不能把 workspace 改到 G: 盘？**
3. **停止 VM 后，手机/平板会不会自动切到桌面版？**

先在 Windows PC 上运行：

```powershell
# 查看 Kimi 桌面版 OpenClaw 配置
Get-ChildItem $env:USERPROFILE\.kimi_openclaw -Recurse | Select-Object FullName

# 查看是否有 openclaw.json
Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -ErrorAction SilentlyContinue | ConvertFrom-Json | ConvertTo-Json -Depth 2
```

同时，截图里的 ID `19e95fa2-2002-8b8a-8000-0000442f1b3e` 和 VM 日志里的 `default_chat_id` 一致，说明**这就是同一个对话端点**！

**关键问题：** VM 上的 kimi-claw 和 Kimi 桌面版的 kimi-claw 使用的是**同一个 deviceId**（`c-kimiclaw-test`）还是不同的？

如果在 Windows 上 `.kimi_openclaw` 目录下也有 `plugins\kimi-claw\device.json`，我们需要确保它和 VM 上的相同，这样 Kimi 云端才认为是同一设备。

先检查配置目录内容，再决定下一步。
user: User Message From Kimi:
[Time: [2026-07-28 Tue 11:14:19 GMT+8]]
PS C:\Users\14270>
PS C:\Users\14270> # 查看是否有 openclaw.json
PS C:\Users\14270> Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -ErrorAction SilentlyContinue | ConvertFrom-Json | ConvertTo-Json -Depth 2
{
 "models": {
 "providers": {
 "kimi-coding": "@{apiKey=sk-kimi-s28GOT9mkqhnQpkp89uh42SslA0dZhOH8NHmI71s6LReFsOUPGXykThZa0CrceAV; baseUrl=https://agent-gw.kimi.com/coding; api=anthropic-messages; headers=; models=System.Object[]}"
 }
 },
 "agents": {
 "defaults": {
 "model": "@{primary=kimi-coding/k2p6}",
 "workspace": "C:\\Users\\14270\\.kimi_openclaw\\workspace",
 "compaction": "@{mode=default; memoryFlush=}",
 "thinkingDefault": "high"
 }
 },
 "plugins": {
 "entries": {
 "kimi-search": "@{enabled=True}",
 "kimi-claw": "@{enabled=True; config=}",
 "openclaw-weixin": "@{enabled=True}"
 },
 "allow": [
 "kimi-claw",
 "kimi-search",
 "memory-core",
 "openclaw-lark",
 "imessage",
 "telegram",
 "qqbot",
 "dingtalk-connector",
 "wecom-openclaw-plugin",
 "openclaw-weixin"
 ]
 },
 "gateway": {
 "auth": {
 "mode": "token",
 "token": "905a1828290d30fb4af23219daba65da"
 },
 "mode": "local",
 "controlUi": {
 "allowedOrigins": "null"
 }
 },
 "browser": {
 "defaultProfile": "openclaw"
 },
 "channels": {
 "imessage": {
 "enabled": false
 }
 },
 "update": {
 "checkOnStart": false
 },
 "tools": {
 "profile": "full"
 }
}
assistant: 找到 Kimi 桌面版的配置了！关键发现：

- **workspace**: `C:\Users\14270\.kimi_openclaw\workspace`（需要改到 G: 盘）
- **kimi-claw 已启用** ✅
- **Gateway token**: 和 VM 不同（这是正常的，桌面版有自己的 Gateway）

现在需要查看 kimi-claw 的完整配置：
assistant: 等你的结果。
user: User Message From Kimi:
[Time: [2026-07-28 Tue 11:15:39 GMT+8]]
PS C:\Users\14270> # 1. 查看 kimi-claw 插件完整配置
PS C:\Users\14270> $content = Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Raw | ConvertFrom-Json
PS C:\Users\14270> $content.plugins.entries.'kimi-claw' | ConvertTo-Json -Depth 10
{
 "enabled": true,
 "config": {
 "bridge": {
 "mode": "acp",
 "url": "wss://www.kimi.com/api-claw/bots/agent-ws",
 "kimiapiHost": "https://www.kimi.com/api-claw",
 "kimiFileDownloadDir": "C:\\Users\\14270\\.kimi_openclaw\\kimi\\downloads",
 "token": "km_b_prod_h1OnDcqVnCiaCFkelL3PTTzXP62BEqEH"
 },
 "gateway": {
 "url": "ws://127.0.0.1:18679",
 "token": "905a1828290d30fb4af23219daba65da",
 "agentId": "main"
 },
 "retry": {
 "baseMs": 1000,
 "maxMs": 600000,
 "maxAttempts": 0
 },
 "log": {
 "enabled": true
 }
 }
}
PS C:\Users\14270>
PS C:\Users\14270> # 2. 查看是否有 device.json
PS C:\Users\14270> Get-Content $env:USERPROFILE\.kimi_openclaw\plugins\kimi-claw\device.json -ErrorAction SilentlyContinue
PS C:\Users\14270>
PS C:\Users\14270> # 3. 查看当前 workspace 内容
PS C:\Users\14270> Get-ChildItem $env:USERPROFILE\.kimi_openclaw\workspace -Recurse -ErrorAction SilentlyContinue | Select-Object FullName
assistant: Kimi 桌面版已配置好！现在有两个 OpenClaw 实例在跑：

| | npm 版 | Kimi 桌面版 |
|--|--------|-------------|
| 路径 | `~\.openclaw\` | `~\.kimi_openclaw\` |
| 端口 | 18789 | 18679 |
| Workspace | VM 上 | `C:\Users\14270\.kimi_openclaw\workspace` |

Kimi 桌面版已经内置了 kimi-claw，token 不同，说明是**独立设备**。手机/平板需要在 Kimi App 里手动切换到它。

## 迁移步骤

### 第一步：修改 Kimi 桌面版 workspace 到 G: 盘

```powershell
# 1. 先备份原配置
Copy-Item $env:USERPROFILE\.kimi_openclaw\openclaw.json $env:USERPROFILE\.kimi_openclaw\openclaw.json.bak

# 2. 读取并修改配置
$content = Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Raw | ConvertFrom-Json
$content.agents.defaults.workspace = "G:\openclaw\workspace"
$content | ConvertTo-Json -Depth 10 | Set-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Encoding UTF8

# 3. 确认修改
Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json | Select-String "workspace"
```

### 第二步：创建 G: 盘目录

```powershell
mkdir G:\openclaw\workspace\memory -Force
mkdir G:\openclaw\workspace\reports -Force
mkdir G:\openclaw\workspace\docs -Force
```

### 第三步：停止 VM 上的 OpenClaw（我这边执行）

先等一下，等我确认你那边配置修改成功后再停 VM，避免断联。

你先执行上面两步，把结果发给我。
user: Pre-compaction memory flush. Store durable memories only in memory/2026-07-28.md (create memory/ if needed). Treat workspace bootstrap/reference files such as MEMORY.md, DREAMS.md, SOUL.md, TOOLS.md, and AGENTS.md as read-only during this flush; never overwrite, replace, or edit them. If memory/2026-07-28.md already exists, APPEND new content only and do not overwrite existing entries. Do NOT create timestamped variant files (e.g., 2026-07-28-HHMM.md); always use the canonical 2026-07-28.md filename. If nothing to store, reply with NO_REPLY.
Current time: Tuesday, July 28th, 2026 - 11:16 AM (Asia/Shanghai) / 2026-07-28 03:16 UTC
assistant: Memory flushed. Now let's continue the migration.

请执行之前那两步（修改 workspace 到 G: 盘 + 创建目录），然后把结果发给我，我确认后停止 VM 上的服务。
user: User Message From Kimi:
[Time: [2026-07-28 Tue 11:16:34 GMT+8]]
PS C:\Users\14270> # 1. 查看 kimi-claw 插件完整配置
PS C:\Users\14270> $content = Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Raw | ConvertFrom-Json
PS C:\Users\14270> $content.plugins.entries.'kimi-claw' | ConvertTo-Json -Depth 10
{
 "enabled": true,
 "config": {
 "bridge": {
 "mode": "acp",
 "url": "wss://www.kimi.com/api-claw/bots/agent-ws",
 "kimiapiHost": "https://www.kimi.com/api-claw",
 "kimiFileDownloadDir": "C:\\Users\\14270\\.kimi_openclaw\\kimi\\downloads",
 "token": "km_b_prod_h1OnDcqVnCiaCFkelL3PTTzXP62BEqEH"
 },
 "gateway": {
 "url": "ws://127.0.0.1:18679",
 "token": "905a1828290d30fb4af23219daba65da",
 "agentId": "main"
 },
 "retry": {
 "baseMs": 1000,
 "maxMs": 600000,
 "maxAttempts": 0
 },
 "log": {
 "enabled": true
 }
 }
}
PS C:\Users\14270>
PS C:\Users\14270> # 2. 查看是否有 device.json
PS C:\Users\14270> Get-Content $env:USERPROFILE\.kimi_openclaw\plugins\kimi-claw\device.json -ErrorAction SilentlyContinue
PS C:\Users\14270>
PS C:\Users\14270> # 3. 查看当前 workspace 内容
PS C:\Users\14270> Get-ChildItem $env:USERPROFILE\.kimi_openclaw\workspace -Recurse -ErrorAction SilentlyContinue | Select-Object FullName

FullName
--------
C:\Users\14270\.kimi_openclaw\workspace\.clawhub
C:\Users\14270\.kimi_openclaw\workspace\.openclaw
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments
C:\Users\14270\.kimi_openclaw\workspace\node_modules
C:\Users\14270\.kimi_openclaw\workspace\skills
C:\Users\14270\.kimi_openclaw\workspace\AGENTS.md
C:\Users\14270\.kimi_openclaw\workspace\all_routes_comparison.png
C:\Users\14270\.kimi_openclaw\workspace\all_routes_complete.png
C:\Users\14270\.kimi_openclaw\workspace\BOOTSTRAP.md
C:\Users\14270\.kimi_openclaw\workspace\draw_all_routes.py
C:\Users\14270\.kimi_openclaw\workspace\draw_all_routes_complete.py
C:\Users\14270\.kimi_openclaw\workspace\draw_intermediate1.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mechanism.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mechanisms.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mechanisms_cycles.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mindmap.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mindmap_final.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mindmap_v2.py
C:\Users\14270\.kimi_openclaw\workspace\draw_mitsunobu_mechanism.py
C:\Users\14270\.kimi_openclaw\workspace\draw_reactions.py
C:\Users\14270\.kimi_openclaw\workspace\draw_route.py
C:\Users\14270\.kimi_openclaw\workspace\draw_route_chinese.py
C:\Users\14270\.kimi_openclaw\workspace\draw_route_horizontal.py
C:\Users\14270\.kimi_openclaw\workspace\draw_route_portrait.py
C:\Users\14270\.kimi_openclaw\workspace\draw_route_topjournal.py
C:\Users\14270\.kimi_openclaw\workspace\draw_structures.py
C:\Users\14270\.kimi_openclaw\workspace\generate_chemdraw_data.py
C:\Users\14270\.kimi_openclaw\workspace\generate_chinese_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_enhanced_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_final_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_final_report.py
C:\Users\14270\.kimi_openclaw\workspace\generate_mindmap_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_mitsunobu_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_portrait_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\generate_topjournal_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\HEARTBEAT.md
C:\Users\14270\.kimi_openclaw\workspace\IDENTITY.md
C:\Users\14270\.kimi_openclaw\workspace\intermediate1_reference.png
C:\Users\14270\.kimi_openclaw\workspace\md_to_pdf.py
C:\Users\14270\.kimi_openclaw\workspace\mechanism_SN2_cycle.png
C:\Users\14270\.kimi_openclaw\workspace\mechanism_step1.png
C:\Users\14270\.kimi_openclaw\workspace\mechanism_step2.png
C:\Users\14270\.kimi_openclaw\workspace\mechanism_step5.png
C:\Users\14270\.kimi_openclaw\workspace\mechanism_TEMPO_cycle.png
C:\Users\14270\.kimi_openclaw\workspace\mechanism_TEMPO_oxidation.png
C:\Users\14270\.kimi_openclaw\workspace\mindmap_final.png
C:\Users\14270\.kimi_openclaw\workspace\mindmap_synthesis.png
C:\Users\14270\.kimi_openclaw\workspace\MindMap_Synthesis_Route.pdf
C:\Users\14270\.kimi_openclaw\workspace\mindmap_v2.png
C:\Users\14270\.kimi_openclaw\workspace\Mitsunobu_Cyclization_Details.pdf
C:\Users\14270\.kimi_openclaw\workspace\mitsunobu_dilution.png
C:\Users\14270\.kimi_openclaw\workspace\mitsunobu_equation.png
C:\Users\14270\.kimi_openclaw\workspace\mitsunobu_mechanism.png
C:\Users\14270\.kimi_openclaw\workspace\Mitsunobu环化方案详解.pdf
C:\Users\14270\.kimi_openclaw\workspace\package-lock.json
C:\Users\14270\.kimi_openclaw\workspace\package.json
C:\Users\14270\.kimi_openclaw\workspace\Phoenix_ELN_词汇对照.md
C:\Users\14270\.kimi_openclaw\workspace\reaction_equations.png
C:\Users\14270\.kimi_openclaw\workspace\report.md
C:\Users\14270\.kimi_openclaw\workspace\SOUL.md
C:\Users\14270\.kimi_openclaw\workspace\structures_for_chemdraw.txt
C:\Users\14270\.kimi_openclaw\workspace\structures_overview.png
C:\Users\14270\.kimi_openclaw\workspace\Synthesis_Proposal_Report.pdf
C:\Users\14270\.kimi_openclaw\workspace\Synthesis_Report_Chinese.pdf
C:\Users\14270\.kimi_openclaw\workspace\Synthesis_Report_Chinese_Portrait.pdf
C:\Users\14270\.kimi_openclaw\workspace\synthesis_route.png
C:\Users\14270\.kimi_openclaw\workspace\synthesis_route_chinese.png
C:\Users\14270\.kimi_openclaw\workspace\synthesis_route_horizontal.png
C:\Users\14270\.kimi_openclaw\workspace\synthesis_route_portrait.png
C:\Users\14270\.kimi_openclaw\workspace\synthesis_route_topjournal.png
C:\Users\14270\.kimi_openclaw\workspace\test_sub.png
C:\Users\14270\.kimi_openclaw\workspace\test_tempo.png
C:\Users\14270\.kimi_openclaw\workspace\test_tempo_plus.png
C:\Users\14270\.kimi_openclaw\workspace\TOOLS.md
C:\Users\14270\.kimi_openclaw\workspace\USER.md
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏.pdf
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏.png
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏.py
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏.svg
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏_v2.pdf
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏_v2.png
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏_v2.py
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_Nature单栏_v2.svg
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_改进版.pdf
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_改进版.png
C:\Users\14270\.kimi_openclaw\workspace\丙二醇路线_改进版.py
C:\Users\14270\.kimi_openclaw\workspace\合成路线_1273567-44-4.pdf
C:\Users\14270\.kimi_openclaw\workspace\合成路线_1273567-44-4.png
C:\Users\14270\.kimi_openclaw\workspace\合成路线_1273567-44-4.py
C:\Users\14270\.kimi_openclaw\workspace\合成路线_1273567-44-4.svg
C:\Users\14270\.kimi_openclaw\workspace\合成路线_结构式.pdf
C:\Users\14270\.kimi_openclaw\workspace\合成路线_结构式.png
C:\Users\14270\.kimi_openclaw\workspace\合成路线_结构式.py
C:\Users\14270\.kimi_openclaw\workspace\合成路线_结构式.svg
C:\Users\14270\.kimi_openclaw\workspace\.clawhub\lock.json
C:\Users\14270\.kimi_openclaw\workspace\.openclaw\workspace-state.json
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments\attachment-20260620-160211-e58cfb.png
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments\attachment-20260620-161715-9601ce.png
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments\attachment-20260620-172555-998b99.png
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments\attachment-20260621-213208-a0730e.png
C:\Users\14270\.kimi_openclaw\workspace\chat-attachments\attachment-20260621-213821-eb2e9e.png
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-name
C:\Users\14270\.kimi_openclaw\workspace\node_modules\decamelize
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi
C:\Users\14270\.kimi_openclaw\workspace\node_modules\which-module
C:\Users\14270\.kimi_openclaw\workspace\node_modules\wrap-ansi
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.package-lock.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode-terminal
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode-terminal.cmd
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode-terminal.ps1
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode.cmd
C:\Users\14270\.kimi_openclaw\workspace\node_modules\.bin\qrcode.ps1
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\CHANGELOG.zh_CN.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\openclaw.plugin.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\README.zh_CN.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\api
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\auth
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\config
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\media
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\monitor
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\storage
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\util
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\channel.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\log-upload.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\runtime.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\vendor.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\api\api.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\api\config-cache.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\api\session-guard.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\api\types.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\auth\accounts.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\auth\login-qr.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\auth\pairing.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn\aes-ecb.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn\cdn-upload.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn\cdn-url.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn\pic-decrypt.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\cdn\upload.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\config\config-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\media\media-download.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\media\mime.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\media\silk-transcode.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\debug-mode.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\error-notice.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\inbound.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\process-message.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\send-media.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\send.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\messaging\slash-commands.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\monitor\monitor.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\storage\state-dir.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\storage\sync-buf.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\util\logger.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\util\random.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\@tencent-weixin\openclaw-weixin\src\util\redact.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-regex\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\ansi-styles\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\camelcase\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui\LICENSE.txt
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\cliui\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\conversions.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-convert\route.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-name\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-name\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-name\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\color-name\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\decamelize\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\decamelize\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\decamelize\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\decamelize\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\test
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\.travis.yml
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\CONTRIBUTING.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\dijkstra.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\LICENSE.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\dijkstrajs\test\dijkstra.test.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\es2015
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\LICENSE-MIT.txt
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\text.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\es2015\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\emoji-regex\es2015\text.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\find-up\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\index.js.map
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\LICENSE.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\get-caller-file\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\is-fullwidth-code-point\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\locate-path\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-limit\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-locate\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\p-try\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\path-exists\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\.eslintignore
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\.eslintrc.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\.prettierignore
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\browser.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov.info
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\base.css
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\bitmapper.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\bitpacker.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\block-navigation.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\chunkstream.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\constants.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\crc.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\favicon.png
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\filter-pack.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\filter-parse-async.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\filter-parse-sync.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\filter-parse.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\format-normaliser.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\index.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\interlace.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\packer-async.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\packer-sync.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\packer.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\paeth-predictor.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\parser-async.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\parser-sync.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\parser.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\png-sync.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\png.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\prettify.css
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\prettify.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\sort-arrow-sprite.png
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\sorter.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\sync-inflate.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\coverage\lcov-report\sync-reader.js.html
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\bitmapper.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\bitpacker.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\chunkstream.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\constants.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\crc.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\filter-pack.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\filter-parse-async.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\filter-parse-sync.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\filter-parse.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\format-normaliser.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\interlace.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\packer-async.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\packer-sync.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\packer.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\paeth-predictor.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\parser-async.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\parser-sync.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\parser.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\png-sync.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\png.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\sync-inflate.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\pngjs\lib\sync-reader.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\bin
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\helper
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\bin\qrcode
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\helper\to-sjis-browser.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\helper\to-sjis.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\browser.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\can-promise.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\server.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\alignment-pattern.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\alphanumeric-data.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\bit-buffer.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\bit-matrix.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\byte-data.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\error-correction-code.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\error-correction-level.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\finder-pattern.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\format-info.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\galois-field.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\kanji-data.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\mask-pattern.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\mode.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\numeric-data.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\polynomial.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\qrcode.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\reed-solomon-encoder.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\regex.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\segments.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\utils.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\version-check.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\core\version.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\terminal
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\canvas.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\png.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\svg-tag.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\svg.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\terminal.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\utf8.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\utils.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\terminal\terminal-small.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode\lib\renderer\terminal\terminal.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\bin
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\example
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\lib
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\test
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\.travis.yml
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\bin\qrcode-terminal.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\example\basic.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\example\basic.png
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\example\callback.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\example\small-qrcode.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\lib\main.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\test\main.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QR8bitByte.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRBitBuffer.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRErrorCorrectLevel.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRMaskPattern.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRMath.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRMode.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRPolynomial.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRRSBlock.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\qrcode-terminal\vendor\QRCode\QRUtil.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\.jshintrc
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\.npmignore
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\.travis.yml
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-directory\README.markdown
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename\LICENSE.txt
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\require-main-filename\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking\LICENSE.txt
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\set-blocking\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\string-width\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\strip-ansi\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\which-module\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\which-module\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\which-module\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\which-module\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\wrap-ansi\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\wrap-ansi\license
C:\Users\14270\.kimi_openclaw\workspace\node_modules\wrap-ansi\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\wrap-ansi\readme.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\y18n\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\yargs.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\apply-extends.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\apply-extends.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\argsert.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\argsert.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\command.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\command.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\common-types.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\common-types.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\completion-templates.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\completion-templates.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\completion.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\completion.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\is-promise.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\is-promise.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\levenshtein.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\levenshtein.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\middleware.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\middleware.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\obj-filter.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\obj-filter.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\parse-command.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\parse-command.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\process-argv.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\process-argv.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\usage.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\usage.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\validation.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\validation.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\yargs.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\yargs.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\yerror.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\build\lib\yerror.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\be.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\de.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\en.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\es.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\fi.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\fr.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\hi.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\hu.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\id.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\it.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\ja.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\ko.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\nb.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\nl.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\nn.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\pirate.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\pl.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\pt.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\pt_BR.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\ru.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\th.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\tr.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\zh_CN.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs\locales\zh_TW.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\lib
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\CHANGELOG.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\LICENSE.txt
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\yargs-parser\lib\tokenize-arg-string.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\LICENSE
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\README.md
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\locales\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\mini\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4-mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\locales\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\mini\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\errors.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\external.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\standard-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\types.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\ZodError.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\datetime.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\discriminatedUnion.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\ipv4.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\object.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\primitives.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\realworld.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\string.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\benchmarks\union.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\enumUtil.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\errorUtil.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\parseUtil.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\partialUtil.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\typeAliases.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\helpers\util.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\locales\en.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\all-errors.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\anyunknown.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\array.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\async-parsing.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\async-refinements.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\base.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\bigint.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\branded.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\catch.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\coerce.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\complex.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\custom.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\date.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\deepmasking.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\default.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\description.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\discriminated-unions.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\enum.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\error.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\firstparty.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\firstpartyschematypes.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\function.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\generics.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\instanceof.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\intersection.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\language-server.source.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\language-server.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\literal.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\map.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\masking.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\mocker.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\Mocker.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\nan.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\nativeEnum.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\nullable.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\number.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\object-augmentation.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\object-in-es5-env.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\object.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\optional.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\parser.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\parseUtil.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\partials.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\pickomit.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\pipeline.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\preprocess.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\primitive.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\promise.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\readonly.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\record.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\recursive.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\refine.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\safeparse.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\set.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\standard-schema.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\string.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\transformer.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\tuple.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\unions.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\validations.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v3\tests\void.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\checks.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\coerce.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\compat.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\errors.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\external.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\from-json-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\iso.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\parse.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\schemas.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\anyunknown.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\apply.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\array.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\assignability.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\async-parsing.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\async-refinements.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\base.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\bigint.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\brand.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\catch.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\coalesce.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\codec-examples.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\codec.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\coerce.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\continuability.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\custom.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\date.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\datetime.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\default.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\describe-meta-checks.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\description.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\discriminated-unions.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\enum.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\error-utils.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\error.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\file.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\firstparty.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\fix-json-issue.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\from-json-schema.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\function.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\generics.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\hash.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\index.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\instanceof.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\intersection.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\json.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\lazy.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\literal.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\map.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\nan.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\nested-refine.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\nonoptional.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\nullable.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\number.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\object.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\optional.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\partial.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\pickomit.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\pipe.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\prefault.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\preprocess.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\primitive.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\promise.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\prototypes.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\readonly.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\record.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\recursive-types.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\refine.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\registries.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\set.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\standard-schema.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\string-formats.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\string.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\stringbool.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\template-literal.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\to-json-schema-methods.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\to-json-schema.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\transform.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\tuple.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\union.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\url.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\validations.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\classic\tests\void.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\api.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\checks.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\config.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\core.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\doc.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\errors.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\json-schema-generator.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\json-schema-processors.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\json-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\parse.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\regexes.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\registries.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\schemas.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\standard-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\to-json-schema.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\util.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\versions.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\zsf.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\extend.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\index.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\record-constructor.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\recursive-tuples.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\be.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\en.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\es.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\he.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\nl.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\ru.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\tr.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\core\tests\locales\uz.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ar.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\az.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\be.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\bg.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ca.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\cs.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\da.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\de.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\en.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\eo.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\es.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\fa.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\fi.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\fr-CA.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\fr.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\he.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\hu.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\hy.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\id.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\is.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\it.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ja.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ka.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\kh.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\km.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ko.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\lt.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\mk.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ms.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\nl.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\no.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ota.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\pl.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ps.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\pt.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ru.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\sl.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\sv.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ta.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\th.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\tr.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ua.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\uk.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\ur.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\uz.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\vi.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\yo.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\zh-CN.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\locales\zh-TW.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\checks.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\coerce.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\external.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\iso.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\parse.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\schemas.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\apply.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\assignability.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\brand.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\checks.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\codec.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\computed.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\error.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\functions.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\index.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\number.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\object.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\prototypes.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\recursive-types.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\standard-schema.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4\mini\tests\string.test.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\src\v4-mini\index.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\errors.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\errors.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\errors.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\errors.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\external.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\external.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\external.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\external.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\standard-schema.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\standard-schema.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\standard-schema.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\standard-schema.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\types.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\types.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\types.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\types.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\ZodError.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\ZodError.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\ZodError.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\ZodError.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\enumUtil.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\enumUtil.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\enumUtil.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\enumUtil.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\errorUtil.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\errorUtil.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\errorUtil.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\errorUtil.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\parseUtil.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\parseUtil.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\parseUtil.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\parseUtil.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\partialUtil.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\partialUtil.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\partialUtil.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\partialUtil.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\typeAliases.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\typeAliases.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\typeAliases.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\typeAliases.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\util.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\util.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\util.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\helpers\util.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\locales\en.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\locales\en.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\locales\en.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v3\locales\en.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\checks.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\checks.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\checks.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\checks.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\coerce.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\coerce.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\coerce.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\coerce.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\compat.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\compat.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\compat.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\compat.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\errors.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\errors.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\errors.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\errors.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\external.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\external.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\external.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\external.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\from-json-schema.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\from-json-schema.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\from-json-schema.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\from-json-schema.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\iso.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\iso.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\iso.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\iso.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\parse.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\parse.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\parse.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\parse.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\schemas.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\schemas.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\schemas.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\classic\schemas.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\api.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\api.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\api.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\api.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\checks.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\checks.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\checks.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\checks.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\core.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\core.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\core.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\core.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\doc.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\doc.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\doc.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\doc.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\errors.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\errors.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\errors.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\errors.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-generator.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-generator.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-generator.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-generator.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-processors.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-processors.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-processors.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema-processors.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\json-schema.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\parse.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\parse.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\parse.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\parse.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\regexes.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\regexes.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\regexes.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\regexes.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\registries.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\registries.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\registries.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\registries.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\schemas.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\schemas.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\schemas.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\schemas.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\standard-schema.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\standard-schema.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\standard-schema.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\standard-schema.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\to-json-schema.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\to-json-schema.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\to-json-schema.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\to-json-schema.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\util.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\util.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\util.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\util.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\versions.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\versions.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\versions.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\core\versions.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ar.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ar.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ar.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ar.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\az.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\az.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\az.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\az.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\be.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\be.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\be.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\be.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\bg.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\bg.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\bg.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\bg.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ca.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ca.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ca.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ca.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\cs.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\cs.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\cs.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\cs.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\da.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\da.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\da.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\da.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\de.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\de.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\de.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\de.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\en.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\en.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\en.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\en.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\eo.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\eo.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\eo.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\eo.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\es.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\es.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\es.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\es.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fa.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fa.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fa.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fa.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fi.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fi.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fi.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fi.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr-CA.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr-CA.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr-CA.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr-CA.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\fr.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\he.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\he.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\he.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\he.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hu.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hu.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hu.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hu.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hy.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hy.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hy.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\hy.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\id.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\id.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\id.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\id.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\is.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\is.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\is.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\is.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\it.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\it.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\it.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\it.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ja.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ja.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ja.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ja.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ka.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ka.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ka.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ka.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\kh.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\kh.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\kh.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\kh.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\km.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\km.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\km.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\km.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ko.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ko.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ko.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ko.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\lt.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\lt.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\lt.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\lt.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\mk.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\mk.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\mk.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\mk.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ms.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ms.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ms.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ms.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\nl.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\nl.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\nl.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\nl.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\no.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\no.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\no.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\no.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ota.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ota.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ota.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ota.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pl.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pl.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pl.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pl.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ps.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ps.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ps.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ps.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pt.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pt.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pt.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\pt.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ru.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ru.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ru.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ru.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sl.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sl.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sl.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sl.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sv.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sv.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sv.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\sv.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ta.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ta.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ta.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ta.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\th.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\th.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\th.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\th.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\tr.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\tr.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\tr.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\tr.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ua.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ua.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ua.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ua.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uk.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uk.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uk.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uk.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ur.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ur.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ur.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\ur.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uz.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uz.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uz.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\uz.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\vi.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\vi.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\vi.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\vi.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\yo.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\yo.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\yo.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\yo.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-CN.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-CN.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-CN.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-CN.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-TW.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-TW.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-TW.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\locales\zh-TW.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\checks.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\checks.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\checks.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\checks.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\coerce.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\coerce.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\coerce.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\coerce.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\external.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\external.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\external.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\external.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\iso.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\iso.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\iso.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\iso.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\package.json
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\parse.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\parse.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\parse.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\parse.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\schemas.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\schemas.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\schemas.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4\mini\schemas.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini\index.cjs
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini\index.d.cts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini\index.d.ts
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini\index.js
C:\Users\14270\.kimi_openclaw\workspace\node_modules\zod\v4-mini\package.json
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-desktop-gateway-policy
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-webbridge-desktop
C:\Users\14270\.kimi_openclaw\workspace\skills\kimiim
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper
C:\Users\14270\.kimi_openclaw\workspace\skills\time-awareness
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat
C:\Users\14270\.kimi_openclaw\workspace\skills\worker-safety
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared
C:\Users\14270\.kimi_openclaw\workspace\skills\.skills_store_lock.json
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\chart-types.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\color-palettes.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\design-principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\interactive-guide.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\python-guide.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\references\r-guide.md
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\scripts\__pycache__
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\scripts\quick_plot.py
C:\Users\14270\.kimi_openclaw\workspace\skills\data-visualization\scripts\__pycache__\quick_plot.cpython-314.pyc
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-desktop-gateway-policy\.bundle-version
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-desktop-gateway-policy\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-webbridge-desktop\references
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-webbridge-desktop\.bundle-version
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-webbridge-desktop\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\kimi-webbridge-desktop\references\operations.md
C:\Users\14270\.kimi_openclaw\workspace\skills\kimiim\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\kimiim\SKILL.md.fingerprint
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\config
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\install.sh
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\config\mcp-snippet.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\config\settings-snippet.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\config\triggers-academic-search.toml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\tests
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\utils
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\academic_search_server.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\config.toml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\requirements.txt
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\arxiv.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\crossref.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\elsevier_common.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\pubmed.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\sciencedirect.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\scopus.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\sources\__init__.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\tests\test_elsevier_live.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\tests\test_mcp_tools.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\tests\test_sources.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\tests\__init__.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\utils\config.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\utils\errors.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\utils\logging.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\mcp-server\utils\__init__.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\citation-parser.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\dedup-engine.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\pubmed-28344011.bib
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\pubmed-28344011.nbib
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\pubmed-28344011.ris
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\ris-bibtex-format.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\search-strategy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\source-tiers.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows\wf1-multi-source-search.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows\wf2-citation-verification.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows\wf3-mesh-strategy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows\wf4-citation-file-mgmt.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\references\workflows\wf5-reference-mgmt.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\scripts\academic_search.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\scripts\converters.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\scripts\format-converter.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\scripts\preflight.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\static\core\routing-and-ops.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-academic-search\static\core\tools.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\evals
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\evals\evals.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\references\journal-scope.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\references\ris-endnote.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\references\script-usage.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\references\search-strategy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\scripts\nature_citation.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\static\core\chinese-mode.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\static\core\principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-citation\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\agents
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\agents\openai.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\chinese-author-alignment.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\fair-metadata-checklist.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\policy-principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\repository-and-identifiers.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\source-basis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\references\statement-patterns.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\static\core\chinese-mode.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\static\core\stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-data\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\evals
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\.gitignore
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-01-bar-charts.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-02-line-trends.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-03-heatmaps.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-04-scatter-bubble.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-05-radar-polar.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-06-distributions.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-07-forest-interval.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-08-area-stacked.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-09-image-plates.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\chart-atlas\atlas-10-network-matrix.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_FPGM
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\Dispersion_motivation.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\Dispersion_observation.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\Dispersion_observation_dis...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\ImmunoStruct_contrastive.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\ImmunoStruct_results_CEDAR...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\ImmunoStruct_results_IEDB.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\ImmunoStruct_schematic.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\assets\RNAGenScape_schematic.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\plot_brute_for...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\plot_correctne...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\plot_correctne...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\plot_rewriting.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\plot_selfcorre...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures\brute_...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures\correc...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures\correc...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures\rewrit...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_brainteaser\figures\selfco...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet\plot_ablatio...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet\plot_compari...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet\figures\abla...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_CellSpliceNet\figures\comp...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\diffusion_swiss_rol...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\plot_comparison_Abl...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\plot_comparison_Gen...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\plot_comparison_Tra...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\diffusion_s...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\fig2_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\fig2_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\fig2_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\fig2_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\figX_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Cflows\figures\figX_compar...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion\plot_idea.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion\plot_illustrati...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion\figures\idea.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_Dispersion\figures\illustr...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_FPGM\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_FPGM\plot_freq_prior.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_FPGM\figures\freq_prior.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\plot_bars.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\raw_data.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\figures\bars_...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\figures\bars_...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\figures\bars_...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ImmunoStruct\figures\bars_...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review\plot_compos...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review\plot_trend.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review\figures\com...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_ophthal_review\figures\tre...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\plot_compariso...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\plot_hole_mani...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\plot_manifold.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\plot_sweep.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures\manifo...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures\manifo...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures\result...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures\result...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_RNAGenScape\figures\result...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL\figures
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL\plot_comparison_rada...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL\plot_posttraining.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL\figures\comparison_p...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\figures4papers\figure_VIGIL\figures\comparison_r...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery\fig1-material-mechanism-rich.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery\fig2-spatial-imaging-rich.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery\fig3-in-vivo-efficacy-rich.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery\fig4-single-cell-systems-rich.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\assets\gallery\fig5-validation-perturbation-rich.png
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\evals\evals.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\api.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\backend-selection.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\chart-types.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\common-patterns.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\demos.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\design-theory.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\figure-contract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\nature-2026-observations.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\qa-contract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\r-template-index.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\r-workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\references\tutorials.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\core\contract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\core\stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\fragments\backend
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\fragments\backend\python.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-figure\static\fragments\backend\r.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\evals
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\tests
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\requirements.txt
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\evals\evals.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references\cn-patent-drafting-guide.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references\corpus-derived-patterns.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references\corpus-pair-audit.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references\draft-schema.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\references\patent-figure-guide.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\audit_claims.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\build_patent_package.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\extract_pdf_text.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\init_patent_project.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\math_to_omml.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\render_flowchart_svg.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\render_patent_docx.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\scripts\validate_patent_draft.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\core\output-contract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\core\principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\invention
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\source
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\task
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\invention\algorithm-software.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\invention\apparatus-system.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\invention\mixed.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\invention\process-material.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\source\mixed-project.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\source\pasted-text.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\source\pdf-text.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\source\scanned-pdf.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\task\claim-set.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\task\disclosure-analysis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\task\full-draft.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\static\fragments\task\paper-patent-audit.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper-to-patent\tests\test_validation.py
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\references\design-and-layout.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\references\figure-assets.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\references\self-review.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\core\output-and-quality.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\core\principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\core\toolchain.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\clinical.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\discovery.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\materials.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\methods.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\resource.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-paper2ppt\static\fragments\paper_type\review.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\latex-layout.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\phrasebank-playbook.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\published-article-patterns.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\section-moves.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\style-guardrails.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\references\writing-strategy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\core\failure-modes.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\core\output-format.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\core\stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\journal
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\language
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\journal\generic.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\journal\nat-comms.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\journal\nature.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\language\en.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\language\zh-to-en.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type\algorithmic.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type\hypothesis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type\methods.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type\research.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\paper_type\review.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\abstract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\conclusion.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\discussion.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\intro.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\methods.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\results.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-polishing\static\fragments\section\title.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\evals
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\evals\evals.json
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\references\figure-extraction.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\references\grounding-rules.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\references\output-spec.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\core\output-contract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\core\principles.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source\doi-arxiv.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source\html.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source\pasted-text.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source\pdf-text.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reader\static\fragments\source\scanned-pdf.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\examples
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\examples\conflicting-reviewers.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\examples\major-revision-with-missing-evidence.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\examples\minor-revision.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\action-mapping.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\chinese-author-alignment.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\comment-taxonomy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\difficult-cases.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\intake-and-routing.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\qa-checklist.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\response-structure.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\source-basis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\references\tone-and-stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\static\core\stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\conflicting-reviewers.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\defensive-draft-audit.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\evaluation-summary.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\impossible-experiment.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\major-revision-missing-evidence.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\minor-revision.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-response\tests\rubric.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\editorial criteria and processes.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\qa-checklist.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\report-structure.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\review-axes.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\reviewer-workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\role-boundaries.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-reviewer\references\source-basis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\agents
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\manifest.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\agents\openai.yaml
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\abstract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\article-architecture.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\chinese-author-workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\conclusion.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\experiments.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\introduction.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\method.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\nature-summary-paragraph.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\paper-review.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\paragraph-flow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\related-work.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\abstract
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\abstract-examples.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\index.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction-examples.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method-examples.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\abstract\template-a.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\abstract\template-b.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\abstract\template-c.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\novel-task-challenge-...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\pipeline-not-recommen...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\pipeline-version-1-on...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\pipeline-version-2-tw...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\pipeline-version-3-ne...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\pipeline-version-4-ob...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\technical-challenge-v...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\technical-challenge-v...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\technical-challenge-v...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\version-1-task-then-a...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\version-2-application...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\version-3-general-to-...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\introduction\version-4-open-with-c...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\example-of-the-three-elemen...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\method-writing-common-issue...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\module-design-instant-ngp.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\module-motivation-patterns.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\module-triad-neural-body.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\neural-body-annotated-figur...
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\overview-template.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\pre-writing-questions.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\references\examples\method\section-skeleton.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\core
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\core\output-format.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\core\stance.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\core\workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\journal
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\language
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\journal\generic.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\journal\nat-comms.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\journal\nature.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\language\en.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\language\zh-to-en.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type\algorithmic.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type\hypothesis.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type\methods.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type\research.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\paper_type\review.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\abstract.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\conclusion.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\discussion.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\experiments.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\intro.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\method.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\related-work.md
C:\Users\14270\.kimi_openclaw\workspace\skills\nature-writing\static\fragments\section\title.md
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\check_figure.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\export_figure.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\layout_tools.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\profile_data.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\setup_style.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scipilot-figure-skill\scripts\visual_qa.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\references
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\skill.json
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\_meta.json
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\references\safety.md
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\lib
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\extract_text.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\fetch_page.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\init_storage.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\list_jobs.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\save_output.py
C:\Users\14270\.kimi_openclaw\workspace\skills\scraper\scripts\lib\storage.py
C:\Users\14270\.kimi_openclaw\workspace\skills\time-awareness\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\time-awareness\SKILL.md.fingerprint
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\.clawhub
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\scripts
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\_meta.json
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\.clawhub\origin.json
C:\Users\14270\.kimi_openclaw\workspace\skills\wechat\scripts\start.mjs
C:\Users\14270\.kimi_openclaw\workspace\skills\worker-safety\SKILL.md
C:\Users\14270\.kimi_openclaw\workspace\skills\worker-safety\SKILL.md.fingerprint
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\core
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\journal-formats
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\README.md
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\core\ethics.md
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\core\paper-type-taxonomy.md
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\core\reader-workflow.md
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\core\terminology-ledger.md
C:\Users\14270\.kimi_openclaw\workspace\skills\_shared\journal-formats\nat-comms.md
assistant: 完美！Kimi 桌面版已经有完整的 workspace 和配置。现在只需要把它搬到 G: 盘，然后切换。

## 迁移步骤

### 第一步：把 workspace 复制到 G: 盘

```powershell
# 创建 G: 盘目录
mkdir G:\openclaw\workspace -Force

# 复制现有 workspace 到 G: 盘（包括所有文件、技能、配置）
Copy-Item -Path "$env:USERPROFILE\.kimi_openclaw\workspace\*" -Destination "G:\openclaw\workspace\" -Recurse -Force

# 确认复制成功
Get-ChildItem G:\openclaw\workspace | Select-Object Name
```

### 第二步：修改 Kimi 桌面版配置指向 G: 盘

```powershell
# 备份原配置
Copy-Item $env:USERPROFILE\.kimi_openclaw\openclaw.json $env:USERPROFILE\.kimi_openclaw\openclaw.json.bak

# 修改 workspace 路径
$content = Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Raw | ConvertFrom-Json
$content.agents.defaults.workspace = "G:\openclaw\workspace"
$content | ConvertTo-Json -Depth 10 | Set-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json -Encoding UTF8

# 确认修改
Get-Content $env:USERPROFILE\.kimi_openclaw\openclaw.json | Select-String "workspace"
```

### 第三步：重启 Kimi 桌面版

修改配置后，需要**重启 Kimi 桌面版**才能生效：
1. 完全退出 Kimi 桌面版（任务栏右键退出）
2. 重新打开 Kimi 桌面版

---

你先执行上面三步，然后告诉我结果。确认 G: 盘 workspace 没问题后，我这边停止 VM 上的 OpenClaw，你再在手机上切换到 Kimi 桌面版设备。
