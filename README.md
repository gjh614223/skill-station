# Skill Station · 技能展示与协同装配板 / Skill Station · Skill Showcase & Assembly Board

[中文](#中文) | [English](#english)

---

## 中文

### 项目简介

Skill Station 是一个面向 AI 智能体技能（Agent Skills）的展示与协同装配板。它将本机已安装技能、WorkBuddy 内置/插件技能与 GitHub 上已核验的上游技能仓库汇总到一张可检索的看板中，并提供对比、场景配方与一键安装能力。

页面为**单文件自包含 HTML**（`skill-station.html`），不依赖外部 CDN，可直接双击打开。

### 数据规模（截至 2026-12-27）

| 项目 | 数量 |
| --- | --- |
| 本机技能目录 | 101 |
| WorkBuddy 内置 / 插件技能 | 33 |
| GitHub 已核验技能条目 | 123（其中 84 项未安装） |
| 技能条目合计 | **257** |
| 分类 / 对比 / 场景配方 / 协同装配链路 | 9 / 8 / 5 / 6 |
| MLA 格式来源引文 | 18 |

原始 `SKILL.md` 描述保持 verbatim（原文照录，不翻译）；中文整理摘要与英文研究/采集日期事实保留原语言并明确标注。

### 主要功能

- **五个视图**：总览、技能库、分类对比、场景配方、来源与说明。
- **检索与筛选**：按关键词、类别、来源、安装状态过滤，点击行或卡片查看详情抽屉。
- **中英切换**：Hero 顶部与底部 Dock 均提供「中文 / EN」切换，语言偏好持久化于 `localStorage('skillStationLang')`，并同步 `<html lang>` 与 `<title>`。
- **一键更新**：在 `server.py` 模式下点击页面头部按钮触发真实刷新；支持全量（本机 + GitHub）与 `--quick`（仅本机离线）两种模式。静态打开 HTML 时给出运行指引。
- **一键安装**：白名单校验 `repo` / `path` / `name`，优先使用 `data/tar/` 本地缓存，否则下载 codeload 源码包，仅提取 `SKILL.md` 所在目录写入 `~/.workbuddy/skills/<name>/`，安装后自动快速刷新页面。
- **视觉与可访问性**：高对比编辑风（墨黑 `#14161a`、纸白 `#f4f1ea`、朱红 `#c92f19`），全部表格采用三线表，支持 `prefers-reduced-motion` 降级。

### 快速开始

直接打开静态页面：

```bash
# 用浏览器打开 skill-station.html 即可
```

如需启用「一键更新内容」与「一键安装」接口，启动本地服务：

```bash
python server.py 8765
# 打开 http://127.0.0.1:8765/
```

HTTP 接口：

| 方法与路径 | 说明 |
| --- | --- |
| `GET /` | 返回 `skill-station.html` |
| `GET /api/status` | 读取 `data/update_status.json` |
| `GET /api/install-status` | 读取 `data/install_status.json` |
| `POST /api/update` | 触发更新；请求体含 `quick` 时仅刷新本机技能 |
| `POST /api/install` | 安装指定技能（支持 `skills` 数组，单次最多 12 项） |

### 文件结构

| 文件 | 用途 |
| --- | --- |
| `skill-station.html` | 生成后的单文件自包含展示板（含数据与交互脚本） |
| `template.html` | 页面模板与样式 |
| `build_board.py` | 读取 `data/*.json` 与 `i18n_en.py`，注入数据并生成 `skill-station.html` |
| `i18n_en.py` | 英文 UI 文案与类别、对比、配方、协同链路的完整英文映射 |
| `update_board.py` / `update_board.bat` | 全量或 `--quick` 刷新数据并重建页面；`.bat` 供 Windows 双击启动 |
| `server.py` | 本地预览服务与 `/api/*` 接口 |
| `install_skill.py` | 白名单校验与技能安装逻辑 |
| `parse_tars.py` | 从 `data/tar/` 源码包解析并合并技能描述 |
| `recover_gh_data.py` | 从本地 `data/tar/` 缓存恢复 GitHub 数据 |
| `data/*.json`、`data/check.js` | 采集结果与构建数据 |
| `data/tar/` | 16 个上游 GitHub 源码包缓存（约 46 MB），供离线解析和安装使用 |

重建命令：

```bash
python update_board.py          # 全量刷新（本机 + GitHub）并重建
python update_board.py --quick  # 仅本机离线刷新并重建
```

### 来源与许可边界

本项目自有代码与脚本按 [MIT License](LICENSE) 开放。`data/tar/` 中的上游源码包以及页面收录的第三方技能描述、名称与链接归各自权利人所有，适用其原始许可（例如 MIT、Apache-2.0、CC-BY-4.0 等），不因本仓库的 MIT 许可而变更授权。页面「来源与说明」视图列出 18 条 MLA 格式引文。

示例引文（MLA 第 9 版）：

> Anthropic. "Skills — Public Repository for Agent Skills." GitHub, https://github.com/anthropics/skills. Accessed 27 Dec. 2026.
>
> Pocock, Matt. "Skills For Real Engineers." GitHub, https://github.com/mattpocock/skills. Accessed 27 Dec. 2026.

---

## English

### Overview

Skill Station is a showcase and collaborative assembly board for AI agent skills. It consolidates locally installed skills, WorkBuddy built-in/plugin skills, and verified upstream GitHub skill repositories into a searchable dashboard, with comparisons, scenario recipes, and one-click installation.

The page is a **single self-contained HTML file** (`skill-station.html`) with no external CDN dependencies; it can be opened directly in a browser.

### Data Snapshot (as of 2026-12-27)

| Item | Count |
| --- | --- |
| Local skill directories | 101 |
| WorkBuddy built-in / plugin skills | 33 |
| Verified GitHub skill entries | 123 (84 not installed) |
| Total skill entries | **257** |
| Categories / comparisons / recipes / bundles | 9 / 8 / 5 / 6 |
| MLA-format citations | 18 |

Original `SKILL.md` descriptions are preserved verbatim. Chinese editorial summaries and English research/collection-date facts retain their original language and are explicitly labeled.

### Features

- **Five views**: Overview, Skills, Category Comparisons, Scenario Recipes, and Sources & Notes.
- **Search & filter**: Filter by keyword, category, source, or installation status; open a detail drawer from any row or card.
- **Bilingual toggle**: "中文 / EN" selectors in the hero header and bottom dock; preference persists in `localStorage('skillStationLang')` and syncs `<html lang>` and `<title>`.
- **One-click update**: Available when served by `server.py`; supports full refresh (local + GitHub) and `--quick` (local-only, offline). Opening the HTML statically displays run instructions.
- **One-click install**: Whitelist validation of `repo` / `path` / `name`; prefers the `data/tar/` local cache, otherwise downloads a codeload archive and extracts only the `SKILL.md` directory into `~/.workbuddy/skills/<name>/`, then triggers a quick rebuild.
- **Visual design & accessibility**: High-contrast editorial palette (ink `#14161a`, paper `#f4f1ea`, vermilion `#c92f19`), three-line tables throughout, and `prefers-reduced-motion` fallback.

### Quick Start

Open the static page directly:

```bash
# Open skill-station.html in a browser
```

To enable the update and install API endpoints, start the local server:

```bash
python server.py 8765
# Visit http://127.0.0.1:8765/
```

HTTP endpoints:

| Method & path | Purpose |
| --- | --- |
| `GET /` | Serve `skill-station.html` |
| `GET /api/status` | Read `data/update_status.json` |
| `GET /api/install-status` | Read `data/install_status.json` |
| `POST /api/update` | Trigger refresh; include `quick` in the body for local-only mode |
| `POST /api/install` | Install requested skills (`skills` array, up to 12 per request) |

### File Layout

| File | Purpose |
| --- | --- |
| `skill-station.html` | Generated self-contained dashboard (embedded data and scripts) |
| `template.html` | Page template and styles |
| `build_board.py` | Reads `data/*.json` and `i18n_en.py`, injects data, writes `skill-station.html` |
| `i18n_en.py` | Complete English UI strings, category names, comparisons, recipes, and bundles |
| `update_board.py` / `update_board.bat` | Full or `--quick` data refresh and rebuild; `.bat` for Windows double-click |
| `server.py` | Local preview server and `/api/*` endpoints |
| `install_skill.py` | Whitelist validation and skill installation |
| `parse_tars.py` | Parse and merge skill descriptions from `data/tar/` archives |
| `recover_gh_data.py` | Restore GitHub data from the local `data/tar/` cache |
| `data/*.json`, `data/check.js` | Collected and build-time data |
| `data/tar/` | 16 upstream GitHub source archives (~46 MB) for offline parsing and installation |

Rebuild commands:

```bash
python update_board.py          # Full refresh (local + GitHub) and rebuild
python update_board.py --quick  # Local-only offline refresh and rebuild
```

### Provenance & License Boundary

The original code and scripts in this repository are released under the [MIT License](LICENSE). Upstream source archives in `data/tar/` and third-party skill descriptions, names, and links displayed on the board remain the property of their respective rights holders and are governed by their original licenses (e.g., MIT, Apache-2.0, CC-BY-4.0); this repository's MIT license does not relicense them. The "Sources & Notes" view lists 18 MLA-format citations.

Sample citations (MLA 9th edition):

> Anthropic. "Skills — Public Repository for Agent Skills." GitHub, https://github.com/anthropics/skills. Accessed 27 Dec. 2026.
>
> Pocock, Matt. "Skills For Real Engineers." GitHub, https://github.com/mattpocock/skills. Accessed 27 Dec. 2026.
