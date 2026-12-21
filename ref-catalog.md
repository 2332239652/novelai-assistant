# 资源文件索引

| 文件 | 内容 | 用途 |
|---|---|---|
| `v5-501-styles-codex.md` | **501 款 V5 画风速查索引表（纯文本，按 #001~#501 编号）** | ⭐ **用户按编号指定画风时必查**：去模特白板的核心画风串、推荐步数/CFG/采样器、专属UC，即插即用 |
| `v5-501-styles.json` | 501 款画风结构化数据（JSON 数组） | 供脚本/程序按 `id` 直接定位调用 |
| `_deprecated_nai3/` | 历史过时归档（原 artist-strings.md / artist-300-styles.txt / nai3-template-codex.md 等） | NAI3/NAI4 遗留，已封存备查 |
| `nai31-artists-full.txt` | NAI3.1 画师 tag 大全（118033 行，每行一个） | 画师名确认，grep 查询 |
| `game-character-tags.md` | 150+ 二游角色标签 | 游戏角色（碧蓝/蔚蓝档案/明日方舟/原神/星铁等） |
| `danbooru-characters-full.txt` | D 站全角色表（1106 行，中英对照） | 冷门角色/皮肤变体 |
| `community-recipes.md` | 元素魔法+解构原典配方 | 特效/氛围场景 |
| `tag-reference.md` | 中文→英文标签速查 | 中文描述转英文标签；主要面向旧模型，V5 按需使用并以自然语言为主 |
| `prompt-templates.md` | 场景和题材模板 | 快速生成常见场景 |
| `danbooru-cn-reference.xlsx` | 5481 条 Danbooru 中英对照 | 按需查阅 |
| `v5-confirmed-artist-strings.md` | **V5 已确认画师串登记册**（用户逐条验收） | 用户说「用我确认过的串/社区A」时直接取用；新串验收后追加入册 |
| `v5-field-corrections.md` | V5 跨场景实测校正 | 姿势/机位 tag 化、版权角色框写法、数字结尾画师名坑 |
| `kr-n5-corpus-analysis.md` | **韩网 N5 大样本语料分析报告**（935 张 · 391 张完整反读） | V5 提示词结构的实战依据：`draw body like artist:X` 手法、负强调配置表、UC 长模板、参数联动、多语言混用、本地反读技术 |
| `q-version-sticker-note.md` | **Q版贴纸风反读记录**（用户指定的单张 O 级样本） | 独有参数组合（CFG 7 + cfg_rescale 0.36 + 832×832）、Q版专属 UC 清单、`tall/long body/long neck` 比例压制法。 |

---
