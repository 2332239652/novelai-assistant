# 质量词、旧负面词、常用画风、茉子画风、表情 §3.1–3.6

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 3.1 标签分类体系

**四大标签类型（官方）**：Quality（`best > amazing > great > normal > bad > worst`）、Aesthetic（`masterpiece`（V4.5+）/ `top aesthetic`（V4）/ `very aesthetic > aesthetic > displeasing > very displeasing`）、Year（`year XXXX` 任何年份）、Dataset（`fur dataset`/`background dataset`/`location`，必须放最前）

**外貌标签**：发长（`very short hair` ~ `absurdly long hair`）、发色（`blonde hair`/`multicolored hair`/`gradient hair`）、瞳色（`blue eyes` 等）、**异色瞳精确控制**（`{{right blue eye}}, {{left red eye}}` 分别指定，避免 `heterochromia` 固定成黄绿）、皮肤（`pale skin`/`tan`/`freckles`）、体型（`skinny`/`curvy`/`large breasts`/`small breasts`）

**服装标签**：应具体到组件（`witch hat`/`beret`/`crown`/`school uniform`/`bikini`/`armor`/`kimono`/`thighhighs` 等）

**画风/媒介（官方）**：传统（`acrylic paint (medium)`/`watercolor (medium)`/`oil painting (medium)`/`ink (medium)` 等）、数字（`pixel art`+`dithering`/`anime screencap`）、艺术风格（`impressionism`/`ukiyo-e`/`photorealistic`/`retro artstyle`）、绘制技法（`painterly`/`sketch`/`lineart`/`no lineart`/`game cg`/`official art`）、配色（`anime coloring`/`colorful`/`pastel colors`/`flat color`/`monochrome`/`high contrast`/主题色 `pink theme`）、特效（`backlighting`/`bloom`/`bokeh`/`depth of field`/`lens flare`/`motion blur`/`soft focus`）

**构图与视角（官方）**：景别（`close-up`/`portrait`/`upper body`/`cowboy shot`/`full body`/`wide shot`）、视角（`pov`/`from above`/`from below`/`from behind`/`profile`/`dutch angle`/`atmospheric perspective`/`fisheye`/`panorama`）、多视角（`multiple views`/`reference sheet`/`turnaround`）、时代（`year XXXX`/`1990s (style)`/`renaissance`）、对象聚焦（`object focus`/`eye focus`/`soft focus`）

**标签顺序**：`1boy, 1girl, characters, series, 其余任意`。V3 对开头敏感；V4+ 最前 dataset 标签；V5 官方强调自然语言理解更强，但没有公开承诺“顺序影响弱”，复杂提示仍应把场景/人数/关键主体放在清晰位置。

## 3.2 可选质量词（复现旧配方时参考）

```
masterpiece, best quality, very aesthetic, absurdres
```
- V5 可替换为 `amazing quality, very aesthetic, high complexity`（complexity 控制描摹量更精准）
- 测试特定画风时：关闭 Add Quality Tags 或给 `very aesthetic` 加 `[]` 降权
- ⚠️ **单层原则（2026-08-25 实测）**：手动质量头与 Add Quality Tags **二选一**，双重注入会把画风拉向模型平均审美、稀释画师串个性；挂画师串时尤其要遵守

## 3.3 旧配方的负面词示例（按目标取舍）

```
lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry,
```

## 3.4 画风示例（按需选用）

以下为历史示例。用户要求个人默认画风时，优先查询其提供的配方。
```
[artist:ask (askzy)], artist:wanke, artist:ciloranko, [[artist:rhasta]], {chiaroscuro}, wlop, [artist:tidsean], [artist:ke-ta]
```

**"茉子画风" / "和茉子一样的画风" / "那个日系画风"** → 用茉子串：
```
ningen_mame, onineko, artist:akizero1510, artist:wanke, [[artist:akakura]], 1.15::year 2024::, masterpiece, -5::artist collaboration::, -2::simple illustration::
```
> 站姿/坐姿/动态三轮锚点测试验证。CFG 5，关 Add Quality Tags。负强调需 V4.5+。

**用户画师串在 V5 上**：可直接复用，也可升级为权重梯度写法（如 `1.5::rella::, 0.95::kedama_milk::, 0.9::ningen mame::, 0.75::artist:mignon::`）——V5 中权重梯度比括号链更可控（见 1.2）

## 3.5 画师混搭进阶

- `artist:name1, artist:name2` → 等权；`(artist:name1), (artist:name2)` → 括号强化
- `0.3::artist:name1::, artist:name2` → 精确占比
- V5：裸名/前缀均可；用权重梯度做主次（见 1.2）
- 多画师混合 CFG 3.5-4；参考 [NovelAIv4-Style-Codex](https://github.com/jsh135790/NovelAIv4-Style-Codex) 1000+ 画师对比

## 3.6 表情控制

- **V5**：`@_@`（晕）、`:d`（小笑）、`:q`（吐舌）、`:3`（猫咪嘴）、`waved mouth`、`smile`、`open mouth` 等字符/标签可尝试；`@_@` 有官方 V5 UC/社区依据，其余属于经验写法，不保证每次精确命中。
- **V4.5 及以下**：优先使用英文标签（`smile`/`blush`/`half-lidded eyes`/`tsurime`/`v-shaped eyebrows`）；V4/V4.5 的 Unicode 文字提示受限，但这不等于所有 ASCII 字符表情都无效。
- Emoji（如 `😊`）不要作为稳定控制手段；需要复现时改用英文表情标签，并记录模型与客户端。
