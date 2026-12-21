# 自定义负面词与 UC 长度 §1.5

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 1.5 自定义 UC 的五类可选排除项

以下层次保留作历史配方的诊断索引。新图先保持原有基础预设，只加与本图冲突的词；不要默认启用所有层。

**第 0 层 · 当前官方 V5 预设**（以官方 UC 页面为准；完整文案随产品页面变化）：
```
Human Focus: lowres, artistic error, film grain, scan artifacts, worst quality, bad quality, jpeg artifacts, very displeasing, chromatic aberration, dithering, halftone, screentone, multiple views, logo, too many watermarks, negative space, blank page, @_@, mismatched pupils, glowing eyes, bad anatomy
Heavy（= Human Focus 去掉末尾 @_@, mismatched pupils, glowing eyes, bad anatomy）
Light: lowres, bad hands, bad anatomy, artistic error, sepia, white haze, worst quality, very displeasing, jpeg artifacts, 0::ai-generated    ← 注意新的 0::ai-generated 负强调用法
```

**第 1 层 · 预设头**（在官方预设基础上按需补 `nsfw` 控制分级）：
```
nsfw, lowres, artistic error, film grain, scan artifacts, worst quality, bad quality, jpeg artifacts, very displeasing, chromatic aberration, dithering, halftone, screentone, multiple views, logo, too many watermarks, negative space, blank page
```

**第 2 层 · 画师黑名单**（防特定画风污染）：
```
artist:xinzoruo, artist:milkpanda, artist collaboration
```

**第 3 层 · 风格排除**（锁死"不要变别的画风"）：
```
4koma, 2koma, toon (style), oekaki, chibi, turnaround, film grain, monochrome, dithering, dated, old, 1990s (style)
```

**第 4 层 · 解剖/构图细化排除**（比社区万金油更细）：
```
mutation, deformed, distorted, disfigured, artistic error, distorted anatomy, anatomical structure error, asymmetrical face, unnatural hair, bad eyes, cloudy eyes, blank eyes, pointy ears, bad proportions, bad limb, bad hands, extra hands, bad hand structure, extra digits, fewer digits, bad legs, extra legs, amputee, distorted composition, bad perspective, multiple views, negative space, animation error, chromatic aberration, disorganized colors, scan artifacts, jpeg artifacts, vertical lines, vertical banding, worst quality, bad quality, lowres, blurry, upscaled, fewer details, unfinished, incomplete, amateur, cheesy, unsatisfactory, inadequate, deficient, subpar, poor, displeasing, very displeasing, bad illustration, bad portrait
```

**第 5 层 · 人数硬控**（角色框定员时防加人）：
```
3girls, 4girls, 5girls, 6+girls    ← 按目标人数周边的数字都排上
```

> SFW 且有"打码/遮挡"需求的图，UC 加 `censored, mosaic, censor`；NSFW 不要加（会打码）。

**实战高频追加（シトラス 全部作例的公共 UC 部分，可直接复用）**：
```
rating:sensitive（锁分级防越界）, variant set, twitter username, realistic, shiny skin, muted colors, chibi
```
- 水彩/老图风可再加 `sepia`；漫画分镜页加 `monochrome` 冲突时改放 base 权重控制

### 🆕 🔴 UC 长度策略修正（2026-10-09 韩网 391 样本实测）

**本批高阶作者的 UC 长度中位 = 1112 字符，约等于正面 prompt（中位 578 字符）的 2 倍。**
这是成图样本的长度分布，不是新图的目标长度。复刻时保留作者原 UC；写新图先解决具体可见的失误，不要复制整套列表。

> 54 种不同 UC 字符串中，**前 3 种覆盖 190 张（48.6%）**，说明 UC 存在高复用模板；实测最长 1847 字符。

**核心 UC token（≥60% 作品共有，共 37 项，可直接作为基底）**：
```
very displeasing, lowres, worst quality, jpeg artifacts, artistic error,
bad quality, logo, film grain, multiple views, dithering, blank page,
scan artifacts, chromatic aberration, halftone, screentone, too many watermarks,
bad hands, unfinished, negative space, incomplete, nsfw, disfigured,
disorganized colors, cheesy, signature, extra legs, deformed, extra digits,
bad eyes, monochrome, bad hand structure, fewer digits, 1990s (style),
artist:milkpanda, fewer details, reference, chibi
```

**标准 UC 头（本语料最通用，可直接复用）**：
```
nsfw, lowres, artistic error, film grain, scan artifacts, worst quality, bad quality,
jpeg artifacts, very displeasing, chromatic aberration, dithering, halftone, screentone,
multiple views, logo, too many watermarks, negative space, blank page,
```

**🆕 画师黑名单（这批作者的共识，62% / 53% 使用率）**：
```
artist:xinzoruo, artist:milkpanda
```

**🆕 UC 进阶写法（韩网实测）**：
- `0::ai-generated::` —— **零权重占位法**：写进 UC 但不激活，占位以便随时调权
- `1.2::worst quality::` —— 给负面词本身加权重强化
- `3::2koma::, 2::multiple views::` —— 用**正权重**在 UC 里压制分格
- `red bed, red sheet, red bedding` —— **场景级定向排除**（防止不该出现的红色床品串味）
