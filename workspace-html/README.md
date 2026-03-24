# Workspace HTML 文档系统

将 OpenClaw workspace 转换为 MkDocs 本地文档站点，支持自动同步和实时重载。

---

## 📦 安装依赖

### 1. 安装 Python 依赖

```bash
pip install mkdocs-material
```

### 2. （可选）安装文件监控依赖

Windows:
```cmd
cd C:\Users\14270\.openclaw\workspace-html
npm install chokidar-cli
```

---

## 🚀 使用方式

### 方式一：简单启动（推荐）

双击运行或 CMD 执行：
```cmd
start.bat
```

功能：
- 同步所有文件到 docs/
- 启动本地服务器 http://127.0.0.1:8080
- 文件变化自动刷新浏览器

### 方式二：自动监控同步（高级）

```cmd
watch.bat
```

功能：
- 持续监控 workspace 变化
- 文件修改自动同步
- MkDocs 自动重载

### 方式三：手动控制

同步文件：
```cmd
sync.bat
```

启动服务器：
```cmd
mkdocs serve
```

---

## 📁 目录结构

```
workspace-html/
├── docs/                  # 文档内容（自动生成，勿手动修改）
│   ├── index.md          # 首页
│   ├── MEMORY.md
│   ├── xx的xxx/
│   └── ...
├── mkdocs.yml            # MkDocs 配置
├── start.bat             # 启动脚本
├── sync.bat              # 同步脚本
├── watch.bat             # 监控脚本
└── README.md             # 本文件
```

---

## 🔧 配置说明

### 修改站点信息

编辑 `mkdocs.yml`：
```yaml
site_name: 你的站点名称
site_description: 站点描述
```

### 自定义主题

Material 主题支持丰富的自定义：
```yaml
palette:
  primary: indigo    # 主色
  accent: indigo     # 强调色
```

---

## 📝 功能特性

- ✅ 自动同步 workspace 文件
- ✅ 实时重载（修改后浏览器自动刷新）
- ✅ 全文搜索
- ✅ 响应式设计（支持手机/平板）
- ✅ 代码高亮
- ✅ LaTeX 数学公式支持
- ✅ 暗色/亮色模式切换

---

## ⚠️ 注意事项

1. **docs/ 目录自动生成** — 不要手动修改，会被 sync 覆盖
2. **首次启动较慢** — 需要构建索引
3. **关闭后重新启动** — 直接运行 `start.bat` 即可

---

## 🔍 故障排除

### 端口被占用
修改 `mkdocs.yml`：
```yaml
dev_addr: 127.0.0.1:8081  # 换一个端口
```

### 搜索不工作
检查是否正确安装了 `mkdocs-material`。

### 文件没同步
手动运行 `sync.bat` 强制同步。

---

## 📚 参考链接

- [MkDocs 文档](https://www.mkdocs.org/)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)