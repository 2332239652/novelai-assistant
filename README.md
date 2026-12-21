# NovelAI Assistant

<div align="center">

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue.svg)](LICENSE)
[![NovelAI](https://img.shields.io/badge/NovelAI-V5-purple.svg)](https://novelai.net/)

**一个面向 AI Agent 的 NovelAI 提示词工程 Skill —— 让 AI 用自然语言帮你写 Danbooru 风格提示词**

</div>

---

## 2026-12-21 · V5 画风图鉴与精确参考

用中文描述画面，取得可复制的提示词。只写词时无需账号或 MCP。已接入生图工具的 Agent 还可以按指定模型、参考图与预算生成图片。

| 想做什么 | 可以直接这样问 | 资料 |
|---|---|---|
| 试画风 | 用图鉴 #082 写一张雨夜车站插画，给出画风串、负面词和参数，只写词 | [501 款画风](v5-501-styles-codex.md) · [JSON](v5-501-styles.json) |
| 复用配方 | 用「动画画风」写一个靠窗读书的镜头，保留午后的侧光 | [画风登记册](v5-confirmed-artist-strings.md) |
| 分配参考图 | 第一张参考人物，第二张参考服装。先检查通道和费用 | [参考图与路由](SKILL.md) |
| 修正动作 | 人物把面具举到额前却遮住了脸，只改必要的词 | [插画检查](v5-illustration-checks.md) |
| 复盘参数 | 同种子换画风时，怎样判断差异来自构图还是配方？ | [盲评记录与局限](ref-lab.md) |

本次新增「夏日祭（安洁莉娜）」「ask1」「anmi1」「强光影」「动画画风」。图鉴按 1–501 编号，程序可用 `id` 定位，读取 `style_string`、`uc`、`steps`、`cfg_scale` 和 `sampler`。公开版仅包含文字和参数，`filename` 用于溯源。原图与 Excel 母表未附带。

主入口按任务分流到 16 份专题资料。原有标签词库、漫画、语料反读及旧模型资料保留。查阅历史接口记录时，以当前客户端实际支持的字段为准。

## 🚀 安装

将本仓库克隆到你的 Agent Skill 目录（如 OpenCode / Claude Code 的 skills 目录）：

```bash
git clone https://github.com/2332239652/novelai-assistant.git
```

已有 Git 克隆可在仓库内运行 `git pull --ff-only`。手动安装请复制整个目录，保留相对路径。

从 [SKILL.md](SKILL.md) 开始，按需打开 [标签与示例](tag-reference.md) 或 [专项索引](topic-index.md)。维护者可运行 `python scripts/check_resources.py` 检查图鉴和文档链接。

## 📚 内容结构

| 文件 | 说明 |
|------|------|
| `SKILL.md` | 核心技能定义：标签语法、权重规则、模型参数、NSFW 体系、工作流 |
| `manga-page-playbook.md` | V5 整页漫画规范：版式声明句 / 逐格方位锚 / 台词载体 / 无台词格标注 |
| `v5-field-corrections.md` | V5 实测校正（历史样本）：姿势机位标签、角色栏写法、权重解析坑 |
| `v5-confirmed-artist-strings.md` | V5 已确认画师串登记册：逐字冻结的可复现配方 |
| `kr-n5-corpus-analysis.md` | 韩网 N5 大样本语料分析报告：935 张反读，WebP EXIF 解析技术、提示词结构统计、负强调配置、参数联动 |
| `kr-high-reuse-recipes.md` | 韩网 N5 高复用画师串清单：8 个风格族（覆盖 367/391 张）的逐字配方与各族参数配对 |
| `root-curated-recipes.md` | 根目录精品逐字配方：13 张精选样本的完整配方 + 题材索引 |
| `q-version-sticker-note.md` | Q版贴纸风反读记录：CFG 7 + cfg_rescale 0.36 + 832×832 参数组合与 Q版专属 UC 清单 |
| `tag-reference.md` | 中文 → 英文标签速查表 |
| `game-character-tags.md` | 二游角色标签参考（碧蓝航线 / 蔚蓝档案等） |
| `danbooru-characters-full.txt` | D站全角色表（1106 行）：冷门角色与皮肤变体（碧蓝航线_(皮肤名) 格式） |
| `prompt-templates.md` | 通用场景提示词模板（Fumo 风、手办风、原画稿风、NSFW 模板等） |
| `_deprecated_nai3/artist-strings.md` | 社区画师串合集 |
| `_deprecated_nai3/artist-300-styles.txt` | 300画风法典·融合类（NAI3）：wlop 系 / 老五样系 / H 特攻等 419 个画师混合串 |
| `nai31-artists-full.txt` | NAI3.1 画师 tag 大全（118033 行，每行一个，grep 速查） |
| `_deprecated_nai3/nai3-template-codex.md` | Nai3 提词法典精华：日语服饰释义表 / 质量词 / 负面词 / 视角光线 |
| `community-recipes.md` | 社区配方（元素魔法 / 解构原典等） |
| `danbooru-dict.md` | Danbooru 标签对照表说明 |
| `Danbooru-Top-Tags.xlsx` | 高频标签数据库 |
| `Danbooru-Tag-Aliases.xlsx` | 标签别名数据库 |
| `danbooru-cn-reference.xlsx` | 5481 条中英标签对照 |

## 🤖 与 MCP Server 搭配使用

[NovelAI MCP Server](https://github.com/2332239652/NovelAI_MCP) 可用于连接生图服务。请先核对已安装版本的工具字段。下面的路由说明适用于支持 V5 精确参考直连的 **novelai.me MCP**，不同服务的字段和计价可能不同。

- V5 Full / Curated 使用 `character_references`，可组合 `character`、`style`、`outfit`。强度范围为 0–5，未指定时沿用工具默认值，省略 `fidelity`。
- 直连时省略 `quality_toggle`。传入 true 或 false 都会切换到 Web。角色框、底图、Vibe、透明背景、`model_mode` 和 V4.5 精确参考也走 Web。
- 先核对预算。精确参考的 `dry_run` 仅校验本地参数，无法确认扣费、鉴权或成图效果。

## 👤 作者

- **歌靡Abyss** - 项目创建者与维护者（本 Skill 由作者创建，并借助 AI 辅助制作）
- 社区画师与配方贡献者（见下方致谢）

## 📄 许可证

本项目维护者有权授权的原创部分采用 [MIT + NO CLAUDE（MITNC-1.0）](LICENSE)。除第 2 条列明的 Anthropic 等排除方外，其他使用者可按条款商用、修改和再分发。再分发时须保留版权、许可声明和第 2 条限制。

第三方内容沿用各自的授权。此前按 MIT 发布的版本保留原授权。 SGSxingchen 的上游贡献继续适用 [原 MIT 许可](THIRD_PARTY_NOTICES.md)。

## 🙏 致谢

- [Danbooru](https://danbooru.donmai.us/) - 标签系统与数据来源
- [NovelAI](https://novelai.net/) - AI 绘画服务
- 社区画师与配方贡献者
