# 成人题材及连续多页示例 §3.7–3.8

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 3.7 NSFW 指南

**评分标签**：`rating:general`（全年龄）/ `rating:sensitive`（温和）/ `rating:questionable`（可疑）/ `rating:explicit`（成人）

**标签体系**（Danbooru 分类速查）：
- 裸体：`nude`/`naked`/`bare shoulders`/`nipples`/`pubic hair`
- 内衣：`lingerie`/`panties`/`bra`/`thong`/`stockings`/`fishnet stockings`/`corset`
- 性行为：`blowjob`/`handjob`/`paizuri`/`vaginal`/`anal`/`penetration`/`creampie`/`facial`
- 姿势：`missionary`/`doggy style`/`cowgirl`/`69`/`rear entry`
- 挑逗：`seductive smile`/`lewd`/`spread legs`/`arched back`/`upskirt`/`ahegao`/`drooling`
- BDSM：`bondage`/`shibari`/`handcuffs`/`collar`/`domination`/`submission`/`spanking`
- 体质：`futanari`/`thick thighs`/`lactation`/`crossdressing`/`pregnant`

**规范**：
1. 先确认尺度（全年龄/可疑/硬核）
2. `rating:explicit/questionable` + 2-3 核心动作标签（别堆太多）
3. 关 Add Quality Tags（避免 `rating:general` 冲突）；UC 不加 `censored`（会打码）
4. V5 建议英文标签（更稳）；V4.5 Full > Curated（硬核）
5. **多角色 NSFW**：参考 1.4 `another` 互动写法 + `1boy, faceless, head out of frame` 处理男方

### 🔬 男性角色的处理经验（2026-10-09 韩网 391 样本专项统计，191 张含男角）

> 统计母体：318 张使用角色框的图中，**191 张（60.1%）含男性角色框**，共 253 个男性框 vs 307 个女性框。
> 结论全部来自这批高阶作者的实际产出，不是理论推演。

**① 核心规律：男方框 ≈ 女方框的 6 成篇幅**

| 指标 | 男性框 | 女性框 |
|---|---|---|
| 框内标签数中位 | **12** | **18** |
| 框内字符数中位 | 157 | 210 |

**同一张图内，83.9% 的男性框比女性框短；51.1% 短到女性框的 6 成以下。**
即：**男方的信息预算要主动砍半**，把细节全部让给女方框。

**② 无脸是主流，但用的是「结构化无脸」而非标签堆叠**

| 写法 | 占比 |
|---|---|
| 完全不含任何面部词汇（`smile`/`face`/`eyes`/`blush`/`looking at` 全无） | **43.1%** |
| 显式 `faceless male` | 40.6% |
| `partially visible`（局部可见） | **31.2%** |
| `out of frame` 系列 | 4.7% |
| `head out of frame` | 0.8% |

> ⚠️ 关键洞察：**43% 的男性框根本没写 `faceless male`，它们靠「不写任何面部词汇」来达成无脸**。
> 也就是说 `faceless male` 不是必需的——**只要你不在男框里提脸，V5 就不会给他画脸**。这比反复强调 `faceless` 更省 token。

**③ 男方信息压缩的三条实战路线**

| 路线 | 写法 | 实测占比 | 说明 |
|---|---|---|---|
| **A · 部位化** | 只写器官：`boy, penis, only penis, erection, huge penis, veiny penis` | 5.1% 走极端，但 `penis` 类词整体出现在多数族 | 最短，适合器官特写镜头 |
| **B · 局部可见** | `1boy, ..., partially visible, white judo uniform, black belt` | 31.2% | 全身在场但只画一部分，保留互动感 |
| **C · 只写在场感** | `1boy, black short-sleeved shirt, black pants unzipped, one erect penis out of pants, standing on the left side of the bed, calm ordinary expression, looking down at her` | — | 完整但克制，**有脸也不画脸细节** |

**④ 服装处理：裤子单独脱，上衣基本保留**

| 写法 | 占比 |
|---|---|
| `pants down` | **21.3%** |
| `pants unzipped` | 4.0% |
| `one erect penis out of pants` | 2.4% |
| 保留上衣（`short-sleeved shirt` 等） | 9.5% |
| `clothed sex` | 2.4% |
| 男方 `completely nude` | 仅 3.6% |

> 💡 **「裤子褪到一半 + 上衣还在」是这批语料的主流男方造型**，比全裸男主更常见，也更容易画对。

**⑤ 男方动作：站立 + 抓握 + 俯视，三个动作占满**

| 动作 | 占比 |
|---|---|
| `standing` | 34.0% |
| `gripping/holding/grabbing` | 29.6% |
| `watching / looking down at her`（只给视线不给脸） | **16.6%** |
| `thrusting` | 13.8% |
| `kneeling` | 10.3% |
| `behind her` / `beside her` | 7.5% / 5.9% |
| `sitting` / `lying` | 4.7% / 7.1% |

> `looking down at her` 是很聪明的写法：**给了男方一个「动作」却没有给他「表情」**，观者知道他在看，但画面不需要画出他的脸。

**⑥ 互动归属：`mutual#` 优先，`another` 少量**

| 语法 | 占比（560 个框） |
|---|---|
| `mutual#sex` / `mutual#double penetration` / `mutual#sex from behind` / `mutual#anal` | 16.4%（最高） |
| `source#...`（主动方） | 13.4% |
| `target#...`（承受方） | 11.2% |
| `another` 自然语言指代 | 10.4% |
| `pov` | 2.0% |

**高频互动标签逐字（可直接复用）**：
```
mutual#sex · mutual#double penetration · mutual#sex from behind · mutual#anal
source#fellatio · target#fellatio · source#handjob · source#ejaculation
source#fingering · target#fingering · source#full nelson · target#full nelson
source#object insertion · target#object insertion · target#cum on body
source#pinning down · source#arms held · source#legs held · source#clothes pull
```

> ⚠️ **`another` 只在 10.4% 的框里出现**——这批作者更偏爱 V4.5 遗产的 `source#`/`target#`/`mutual#` 显式语法来做归属，而不是全靠自然语言。中文 `another` 路线可用，但不是唯一解。

**⑦ 男方外形：强类型化，服务于反差**

| 特征 | 占比 |
|---|---|
| `muscular` | 43.1% |
| `fat man` | 8.3% |
| `old man` | 5.1% |
| `대머리`（韩文·秃头） | **40.3%** |
| `dark skin / dark-skinned` | 2.0% |
| `belly hair / body hair / chest hair` | 2.8% |
| `netorare` / `ntr` | 2.0% |
| 生殖器细化（`veiny`/`erection`/`testicles`/`large`） | 各 1.2%–5.1% |

> 🔑 **`대머리`（秃头）单族使用 102 次**，集中在三个同门目录——说明这是**该画风族的一个角色设定特征**，不是通用规则。但方向值得注意：**男方走「强类型化」而不是「美型」**（秃/胖/老/肌肉），用外形反差烘托女方。

**⑧ 坐标：男方不需要特殊摆放**

253 个男性框的 `centers` 中位 = **(0.50, 0.50)**，与女性框完全一致；仅 5.9% 落在画面边缘。
→ **不需要刻意把男方推到角落**，正常给坐标即可，「少写信息」就已经达成弱化效果。

**⑨ 可复用模板（三档，按分寸递增）**

```
① 器官特写档（最短，5% 语料用法）
   boy, penis, only penis, erection, veiny penis, testicles

② 局部在场档（最主流，31% 用法）★ 推荐起点
   1boy, faceless male, tall, muscular male, partially visible,
   pants down, penis, thrusting, gripping her hips,
   white judo uniform, black belt

③ 完整克制档（有脸但无表情，适合需要环境的场景）
   1boy, black short-sleeved shirt, black pants unzipped,
   one erect penis out of pants, standing on the left side of the bed,
   calm ordinary expression, looking down at her
```

> 📌 **一句话总结**：男方处理的核心不是「怎么藏」，而是**「怎么少写」**——篇幅砍到女方的 6 成、裤子只脱一半、动作只留站/抓/看三个，剩下的全部预算给女方框。

### 🔴 精读纠正（2026-10-09 补 · 12 张全图人工通读后修订）

> 上面 ①–⑨ 全部来自统计。**对着图逐一核对后，有一条必须推翻**——统计能看频率，看不出作者的真实意图。

**`faceless male` 不会让男方没脸。** 三条独立证据：

| 证据 | 内容 |
|---|---|
| 看图 | 样本 04（道场对峙）/ 05（三男场景）/ 07（献花场景）**三张都写了 `faceless male`，画面里男方都有完整的脸**（侧脸、微笑、秃头特征清晰可见） |
| 代码 | 130 个含 `faceless male` 的框里，**66.9%（87 个）同时写了面部词汇**（`smile`/`grin`/`laugh`/`smirk`） |
| 反证 | 样本 04/05/07 都**没有**给男方写任何脸部细节词，但脸照样画出来了 → 「不写面部词就能无脸」**也不成立** |

> **正确理解**：`faceless male` 更接近**「这是个不重要的男性配角」的语义标签**，意思是「不用刻画他 / 不给脸部特写」，**而不是「把脸抹掉」**。
> **真要彻底去脸**：只能用 `head out of frame` 或构图裁切——但这批语料里 `head out of frame` 只占 0.8%，说明**这批作者根本不在意男方露脸**（他们更在意把表情刻画预算留给女方）。

**另一条重要发现：角色框有近一半不是「人」。**
832 个框里 **378 个（45.4%）完全不含人物名词**，而被用作：手/肢体单框（35.3%）、道具（22.4%）、文字标题（6.1%）、人群背景（3.2%）、视觉特效（1.3%）。
逐字样本：
```
hand entering frame from the edge of the screen, thumbs up, director's hand
puddle, wet tatami, urine puddle spreading on the floor
large wet stain on the white sheet
speech bubble, text: "Action!"
faceless crew members applauding, clapping hands, smiling, in the background
```
> 🔑 **这才是角色框的正确心智模型：不是「一人一框」，而是「一个画面元素一框」**。
> 手、体液、道具、文字各自独立占框、各自带坐标——这就是它们能精确调度构图（左手在左、右人在右）却几乎不写方位词的原因。
> 详细报告见 `kr-n5-corpus-analysis.md` §十一。

## 3.8 本子/连续多页 NSFW 漫画 ⚠️

**核心原则**：角色一致性靠参考图链 + 强加权角色标签；男方越省越好；画面聚焦女性与关键部位；背景简单明亮；分镜有节奏。

> 📌 **男方处理的量化标准见 §3.7 末尾「男性角色的处理经验」**（韩网 391 样本专项统计）：男方框篇幅砍到女方的 6 成、43% 的框靠「不写面部词汇」达成无脸、`partially visible` 31%、`pants down` 21%。下面的三档方案与那批实证一致，可配合使用。

**男方三档方案**：
| 方案 | 写法 | 适用 |
|---|---|---|
| POV 第一人称（首选） | `pov, first person view` | 观者=男方，零翻车 |
| 局部出镜 | `hand only, arms only, penis, partial body` | 显示互动不画全身 |
| faceless 兜底 | `faceless male, faceless, {no face}, head out of frame` | 全身但无脸（脸对脸场景易翻车，改用 POV） |

> 🆕 **韩网实证补充（2026-10-09）**：POV 在该语料里只占 2.0%，主流其实是**「多角色框 + 男方结构化无脸」**路线——
> 女方正脸出镜、男方在场但 `partially visible`（31.2%）或干脆不写面部词汇（43.1%）。
> 三档方案偏向「单人视角」，语料偏向「双人分框」，两种都能用，按目标构图选。

**画面聚焦**：景别（`portrait`/`upper body`/`cowboy shot`/`close-up`/`head out of frame`）、部位焦点（`pussy focus`/`breast focus`/`ass focus`/`penetration focus`）、表情张力核心（`looking at viewer`/`half-lidded eyes`/`ahegao`/`blush`/`tears`/`drooling`）、身体细节（`sweat`/`wet`/`glossy`/`hickeys`）、明暗（`bright lighting` 主力；`chiaroscuro` 少用）、画风（`soft shading`+`sharp highlights`+`painterly`，阴影用邻近色）

**角色一致性**：若当前模型/客户端开放参考图，才使用参考图链；`reference_strength` 0.7-0.8、单张 0.65 等是本地经验，不是稳定保证。无参考图时可用角色词条适度加权（如 `1.3::amiya (arknights)::, {{white hair}}, {{purple eyes}}, {{rabbit ears}}`）和固定串逐字复用，再用同 seed 对照漂移情况。

**分镜节奏**：铺垫（全衣/半衣）→ 前戏（口交/指交）→ 正戏（骑乘/正常位/后入）→ 高潮（内射/颜射+ahegao）→ 收尾（afterglow）；景别 wide→medium→close 交替；极端角度每本 1-2 处

**执行纪律**：连续生成必须由用户明确发起并遵守当前服务限流；不要自动批量轰炸或对 429 循环重试。多页任务按用户确认逐张生成，失败时先报告并记录参数；交付后自查仅当用户授权（只概述不评分不迭代）。

---
