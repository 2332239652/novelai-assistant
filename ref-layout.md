# 漫画分格、随机语法与界面 §1.10–1.11

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 1.10 整页漫画直出工作流（V5 官方能力 + 社区作例）

> 📌 **2026-09-11 增补（优先于本节公式）**：整页漫画完整规范见同目录 **`manga-page-playbook.md`**（版式声明句 / 逐格一条带方位锚 / 逐格描述写在 base 而非角色栏 / 角色栏只放外观 / 人数按单格算 / 台词写进所属格并说清载体 / 无台词格明写 `No text in this panel`）。
>
> 📌 **跨场景实测校正见 `v5-field-corrections.md`**，其中三条与旧口径冲突，冲突时以校正文为准：
> ① **姿势与机位必须用 tag 而非句子**（实测 4/4，句子会把肢体画糊、多出腿）——修正 §1.7 的 NL 优先范式；
> ② **版权角色的角色栏只写 `girl, 角色名`**，不要列发色/发型/眼睛——修正 §3.8 的角色锚点写法（原创角色则一个锚点都不许删）；
> ③ **画师名以数字结尾紧跟 `::` 会被解析成权重数值**（`na_tarapisu153::` = 权重 153，炸串）——这解释了 `v5-confirmed-artist-strings.md` 里 na_tarapisu153 组合的「红色噪点崩坏」，安全写法是 `name, ::`。

官方模型页明确 V5 可以在单图中生成 fully paneled comics；版面细节、角色多框复用和对白布局属于社区/教程作例，不保证每次稳定，无需把它当成替代逐格制作的硬承诺。

**基础配方**（シトラス 四格作例实录）：
```
base: 1girl, 1boy, best quality, very aesthetic, high complexity, anime style illustration,
      lineart, year 2026, rating:general, no text, greyscale with colored background,
      0.2::pale pink theme::, monochrome, indoors, comic style, halftone, border
UC:   nsfw, lowres, ... (标准五层), rating:sensitive, variant set, twitter username, chibi
```

**核心技法**：
1. **版面用自然语言指挥**：官方支持直接描述分镜布局（"左上大格、右下两小格"类描述）；也可用 `comic style, halftone, border` 等标签定调
2. **一个角色可占多个角色框**：同一角色在不同格子里各开一框，分别写该格的镜头——框 1 `from above, speech bubble`、框 3 `seiza, three quarter view, wavy mouth`（同一人物特征逐字复用）
3. **对白直接写进角色框**：`speech bubble, text:入って どうぞ` / `thought bubble, text:指摘したら バレるよな…`
4. **每格机位独立控制**：camera angle 写在各角色框里（`from above`/`from behind`/`three quarter view`），不进 base
5. **人数标签照常放 base**（`1girl, 1boy`），坐标按格子位置给
6. 日文对白可直接输入/生成；中文亦可尝试

## 1.11 Prompt Randomizer 与 UI 生产力（官方语法）

**Prompt Randomizer 随机器**（提示词内 `||选项A|选项B|选项C||`，每次生成自动掷骰，同 seed 也重新随机）：
- 基础：`1girl, ||red hair|blue hair|green hair||, rain`
- 部分 tag：`1girl, ||red|blue|green|| hair`
- **随机权重**：`||1.5::|0.5::|::||rain::`（每次随机加强/减弱/不动）
- **空选项技巧**：选项写成单独一个逗号 `,` 即为"什么都不加"（多余逗号自动清理）
- 组合抽卡：发型 × 服装 × 配件 多段随机器串联，一次 prompt 批量探索

**Prompt Chunks（UI 功能）**：齿轮 → Prompt Chunks 页签可保存常用标签组；输入框打 `@` 呼出、拖拽插入；嵌套引用用 `!macro:ChunkName!`（大小写敏感）；服务端存储跨设备同步。注意 chunk 内含单个 `|` 可能误触发多角色语法，建议以逗号结尾。

**Decrisper**：Prompt Guidance 滑条旁的开关，缓解高 Guidance 的色彩伪影；高 CFG 出图建议开启。

---
