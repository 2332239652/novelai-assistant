> 历史资料，仅用于复查旧任务。当前参考图能力与路由请查 [主说明](SKILL.md) 和 [参数说明](ref-settings.md)。

# 历史核对记录，按日期查阅

## 官方文档核对记录

- **2026-07-31**（第一轮直连 docs.novelai.net，V4.5 时代）：V4/V4.5 均 T5 不支持 Unicode；512 tokens 上限；负强调仅 V4.5+；官方采样器推荐；Add Quality Tags 各模型追加内容；UC 预设完整列表；多角色/文字渲染/随机器/参考图/重命名标签/画风教程
- **2026-08-08**（第二轮复核）：ucPreset 数值语义（0=无/1=Light/2=Heavy/3=Furry·Human Focus）；img2img 默认 Strength=0.7；Enhance/Upscale 原理；Seed Exif；Upscale 4× 限制；参考图画布适配；文字渲染多个 Text 空行分隔
- **2026-08-10**（第三轮：本地教程包）：新增 NAI3 资源文件、Director Tools、Nai4 画风测试表、NAI3 老五样定义
- **2026-08-22**（第四轮 V5 适配）：加入 V5 Full/Curated 的基础能力、1471/703 effective prompt tokens、22 个 distinct characters、透明背景、文字/漫画、多角色定位和 V5 标签；当时对 tokenizer、参数和参考图可用性的判断证据不足，现已按后续官方页面复核。
- **2026-08-23**（第五轮 V5 导演式升级，本轮）：
  1. **新增"V5 导演式提示词法"完整章节**（结构分层/权重梯度/画师双写法/another 互动/AIC 与坐标/UC 五层/V5 参数/复杂度标签/画风范式/角色框模板）
  2. **V5 UC 预设实战化**：官方 Human Focus 基础上扩展画师黑名单+风格排除+解剖细化+人数硬控五层
  3. **复杂度标签经验**：`low/medium/high/ultra complexity`（V5 社区/教程写法，具体效果需实测）
  4. **V5 表情控制**：`@_@`/`:d`/`:q`/`waved mouth` 等字符表情（官方/社区可尝试；不要归因于未被官方确认的 tokenizer）
  5. **MCP 使用文档化**：`aic` 参数、坐标模式、反读记录分析方法、本环境 MCP 修复说明
  6. **V5 画风范式**：`anime style illustration, thick lineart, anime coloring, year 2026, high complexity` 等实战组合
  7. 保留 V4.5/V4/V3 完整知识作为兼容层（用户指定旧模型时启用）
- **2026-08-23（第六轮 V5 崩溃排除实验，NSFW 沙难题实测）**：
   8. **V5 负强调崩溃实证**：V4.5 配方含大倍数负强调（`-5::artist collaboration::` 等）在镜像路径上五连崩（溶解噪点）；轻量负强调（`-1::realistic::`）仍可用
   9. **V5 画师串改写规则**：V4.5 串（裸标签+中括号+负强调）→ 权重梯度 + 去负强调；给出茨子串 V5 兼容版范本
   10. **单角色框负载上限**：单一角色框不宜堆 25+ 标签；复杂立意拆分至 base（场景/风格）与角色框（角色/动作/表情）各司其职
   11. **NSFW 实用配方**：`rating:explicit` + 关 Add Quality Tags（防自动加 rating:general）；刻度线类立意用 `yellow lines painted on belly with tick marks, measure marks on stomach` 可稳定渲染

- **2026-08-25（第七轮 NAI5 全面审计，本轮）**：
  - **信息源升级**：官方 OpenAPI（image.novelai.net/docs/doc.json）确认 V5 参数面；三套抓包逆向实现交叉验证（Auto-NovelAI-Refactor / NAIWeaver / kirafishy NaiPromptManager）；GENYTOOLS 能力矩阵；シトラス note 教程 7 组作例全文；PTT/LINUX DO 内测讨论。审计报告：（本地存档）
  - **修正错误**：①将 CFG 7 降为 5-6 的起点建议；②当前 MCP 枚举不含 `nai-diffusion-5-curated-inpainting`，具体重绘路由仍按当前 UI/API 验证；③把 V5 Inpaint、Vibe、Precise 的限制从永久断言改为版本化能力检查
  - **过时更新**：①V5 官方口径为最多 22 个 distinct characters；32 框、肩部锚点和连续坐标只保留为实现/社区观察；②官方 Quality Tags 文本按当前页面校准（Standard=`very aesthetic, masterpiece, no text`）；③负强调的官方示例与本地崩坏现象分开记录；④1471/703 effective prompt tokens 与 Full 750/Curated 374 字符现已有官方页面依据；⑤固定放大倍率、V5 参考图限制和额度换算不作永久结论
  - **新增章节**：1.10 整页漫画直出工作流（comic style 配方/一角色多框分镜法/框内对白）、1.11 Prompt Randomizer（`||a|b|c||` 随机权重/空选项技巧）与 Prompt Chunks、Decrisper
  - **新增知识**：透明背景完整指南（straight_alpha/tag_hint/fake transparency/JPG 丢 alpha）、官方 V5 UC 预设与实战追加包、引号/Prompt Randomizer/Prompt Chunks、语言策略、Furry 模式、Enhance 和双模型工作流；其中官方页面确认的能力与本地/社区经验必须分开记录，额度换算和具体实现参数随版本复核

- **2026-09-14（第八轮 参考图能力官方核实，本轮）**：
  - ⚠️ **【2026-09-15 已被实测推翻，见下方 2026-09-15 条】** 本节的「Vibe Transfer 已支持 V5」结论错误：官方 encode-vibe 对 V5 实测返回 **500**，官方生成带 `reference_image_multiple`（Vibe 字段）也 500；`precise_references` 是**镜像站字段名**，官方 API 静默忽略（官方 schema 里 0 次出现），所以本节当时的"V5 传参考图通过参数校验"实为**字段被忽略的普通文生图**。保留原文仅为留痕。
  - **结论落地（原文，已失效）**：Vibe Transfer 已支持 V5——官方 encode-vibe 对 `nai-diffusion-5-full` 按 2 Anlas 标准计价（与 V4.5 完全一致），文档措辞为「V4 or higher」且无 V5 排除；Precise Reference 仍仅 V4.5（官方文档原文 "only available on our V4.5 models"）
  - **探测方法**：0 Anlas 账户的全 402 计价矩阵（encode-vibe / generate-image × V5 / V4.5 × 裸生成 / 参考图）——服务端报价可见；参考图请求通过参数校验（402 计费而非 400「不支持」），即「V5 传参考图会报错」的旧说法实为没点数的 402
  - **附带发现**：pst- 令牌官方直连时连裸 V5 生成（832×1216@23 步，MCP 同构 payload 含 v4_prompt）也 402 Required: 26，免费电量疑似仅官方网页客户端会话可用；镜像 api.mmw.ink/nai 为 OpenAI 风格协议（非官方透传），只转发官方计费错误
  - **新增约束**：顶部新增「免费电量默认约束」——用户未明确要求时，Steps ≤28 + 常规分辨率 + 单张 + 无 base image + 无参考图；同步更新 MCP generate_image 工具描述（src/index.ts 8 处 + dist 重建）

- **2026-12-09（中转站 V5 Precise Reference 联调更新）**：
  - 中转站开放 API `POST https://api.novelai.me/v1/ai/generate-image` 接受 `Bearer uai_`，V5 Full 三参考组合 `character` + `style` + `costume` 实际返回 HTTP 200、单张 PNG（seed `20261209`）。
  - V5 API payload 使用 `director_reference_images`、`director_reference_descriptions`、`director_reference_strength_values`、`director_reference_secondary_strength_values`、`director_reference_information_extracted`；V5 的 secondary strength 必须设为 0（设 1 返回 400）。
  - 当前 MCP 版本将 `character_references[]` 路由至该 API，V5 Full/Curated 不需 Web JWT 或浏览器；`outfit` 映射为服务端的 `costume`。外部 type 只接受 `character`、`style`、`character&style`、`outfit`、`costume`，内部 caption 名称不作为调用参数。
  - 纠正 2026-09-15 节中的旧结论：该结论描述当时 NovelAI 官方直连接口；不适用于 2026-11-24 后的官方 V5 能力更新，也不适用于本次已验证的 novelai.me 中转 API。

- **2026-09-15（第九轮 参考图能力终审 + 权重解析坑；仅作为当时官方直连接口的历史记录）**：

  > **历史结论已被后续版本取代**：2026-11-24 官方将 Precise Reference 扩展到 V5 Full / Curated；2026-12-09 本地 novelai.me API 已验证 V5 Full 三类参考组合成功。当前能力和路由以本节前方的 V5 能力矩阵、第四部分 A2 路由为准。

  ### ① 当时的参考图能力判断（已过时）：官方 V5 不支持，V4.5 可用

  - **当时的官方口径（已过时）**：[Precise Reference 页](https://docs.novelai.net/en/image/precisereference/) 曾注明仅支持 V4.5；2026-11-24 官方已发布 [V5 Precise Reference 更新](https://journal.novelai.net/precise-reference-v5/)，明确 Full / Curated 支持角色、画风、服装参考自由组合。
  - **社区印证**：[日文 V5 升级公告](https://pncr.jp/ai_illust/novelai/) 把「精密参照」列入 **未対応**（作者：没有精密参照就保不住同一角色，先留在 V4.5）；[Lab AI V5 评测](https://lab.main.jp/ai/posts/novelai-diffusion-v5-deep-dive/) 写明 "Precise Reference や Vibe Transfer 等の V4.5 強力機能は **V5 未対応**，使用时自动切回 V4.5"
  - **官方字段名（关键纠正）**：官方 schema 里**没有 `precise_references`**（那是镜像站字段名，**官方 API 对未知字段静默忽略**，这是此前"参考图疑似生效"实为提示词锚定在起作用的根因）。官方用的是：
    ```
    director_reference_images                     // 数组，base64 裸串（无 data: 前缀）
    director_reference_descriptions               // V4ConditionInput 数组；caption.base_caption 填 "character" 或 "character&style"
    director_reference_strength_values            // 0-1 强度
    director_reference_secondary_strength_values  // 0-1 → 对应官方 Fidelity 滑条
    director_reference_information_extracted      // 0-1
    ```
    **图片必须为 1024×1536 / 1536×1024 / 1472×1472，用黑边填充到该尺寸**（官方原文 "with black padding to fit"）
  - **实测结果**：V5 + 上述正确字段 → **400** `Error encoding v4 director references: ... invalid.prod-ai.svc.cluster.local ... no such host`（V5 未接入 director 编码服务，400 属预期）；**V4.5 + 同一套字段 → 200 成功**，角色框只写 `girl`（**零锚定**）即自动还原出参考角色（浅蓝发＋绿瞳＋白荷叶衬衫＋黑束腰金扣＋深色裙＋黑鞋）→ **机制真实有效，仅 V4.5 可用**
  - **V4.5 可用参数组**：`nai-diffusion-4-5-full` · `params_version: 3` · steps 28 · CFG 6 · `k_dpmpp_2m` · 1216×832（或竖图）
  - **当时的计费观察（已过时）**：该次 V5 请求因当时服务端路由返回 400；V4.5 参考图计费随后也由官方更新按 UI 显示金额正确扣费。当前以官方 2026-11-24 V5 更新为准：Precise Reference 每张 5 Anlas。

  ### ② 画师权重「数字结尾」解析坑（崩坏真凶，2026-09-15 三组对照定案）

  - **对照实验**（同场景同 seed `20260912`，NSFW 立绘协议，唯一变量是权重写法）：
    | 组 | 画师串 | 合计 | 结果 |
    |---|---|---|---|
    | A | `1.2::artist:ask::, 0.7::artist:as109::` | 1.9 | ❌ 崩坏（粉红 QR 噪点） |
    | B | `0.55::artist:ask::, 0.45::artist:as109::` | 1.0 | ❌ 崩坏（粉红 QR 噪点） |
    | C | `0.55::artist:ask::, 0.45::artist:as109**, **::` | 1.0 | ✅ 干净 |
  - **结论**：崩坏与"权重合计是否≈1"**无关**（B 已证伪此传闻）；真凶是 **以数字结尾的画师名紧贴 `::`**——`as109::` 被权重解析器误读（与既有记录的 `na_tarapisu153::` → 权重 153 同源）
  - **规则**：**任何以数字结尾的画师名/标签，用数值权重写法时必须写成 `N::xxx, ::`（逗号断开），或改用括号链 `[[artist:xxx]]`、或把 `::` 换成普通逗号分隔**。法典里 as109 一律写作 `[[wlop,artist:as109]]`/`[[[artist:as109]]]`，从不让数字紧贴 `::`
  - **未决**：「V5 多画师权重宜 0.x、合计≈1」这条**尚未证实**（本实验只证伪了它是崩坏原因）；要验证需用无解析坑的画师名做质量对照（如 `0.5::artist:ciloranko::, 0.5::artist:rella::` vs `1.2::artist:ciloranko::, 1.2::artist:rella::`）

  ### ③ 环境与限流补充

  - **429「Concurrent generation is locked」比想象中顽固**：间隔 85s / 95s 仍被拒，**等 180s 才通过**；疑似同账户其他客户端（网页端/桌面端）在生成时锁更久。遇到 429 不要连点，直接拉长到 2-3 分钟
  - 本机 pwsh 实为 **Windows PowerShell 5.1**（不跟随 308、IWR 非交互模式报错、无 System.Net.Http）；对外请求统一用 `curl.exe -K <配置文件>`，令牌放配置文件里、`-x http://127.0.0.1:10808`
  - 抓 403 反爬站（贴吧/NGA/pixiv）可用 **无头 Edge + 用户真实配置**：`msedge.exe --headless=new --user-data-dir="<真实 Edge 配置>" --virtual-time-budget=9000 --dump-dom "<URL>"`

**V5 知识来源声明**：官方来源以当前页面为准：[Models](https://docs.novelai.net/en/image/models)、[Text Rendering](https://docs.novelai.net/en/image/textrendering)、[Multi-Character Prompting](https://docs.novelai.net/en/image/multiplecharacters)、[Steps & Prompt Guidance](https://docs.novelai.net/en/image/stepsguidance)、[Quality Tags](https://docs.novelai.net/en/image/qualitytags)、[Undesired Content](https://docs.novelai.net/en/image/undesiredcontent)、[Subscription](https://docs.novelai.net/en/subscription) 与 [Image API Swagger](https://image.novelai.net/docs/doc.json)。社区补充包括 [シトラス V5 教程](https://note.com/aiillust000/n/n239e76e3d07d)、[V5 发布后体验](https://note.com/itsuki_ailab/n/n8a7cf90612f6)、[多画师/客户端实现](https://github.com/XTOGENY/ComfyUI-NovelAI-GENYTOOLS)。社区经验必须记录模型、prompt、UC、seed、steps、CFG、尺寸、sampler 和客户端版本；缺少这些信息时只能作为启发，不能当成可复现定律。

- **2026-09-29（第十轮 🔴 积分计费口径更正，用户指出后核实）**：

  ### ① 常规出图不扣积分（推翻本 skill 此前全部积分口径）

  - **用户指正**：纯文生图生成 V5 的 832×1216、1216×832、1024×1024 这三张图**仅消耗电量、不需积分**。助手此前报「32 积分」是错的
  - **核实方法**（全部免费、不出图）：用站点权威计价端点 `POST /api/v1/calculate_cost` 逐点扫描 + 交叉验证 `/api/v1/novelai/v5-energy-policy` + 读积分流水 `/api/v1/membership/points/records`
  - **流水铁证**：本环境两张出图记录均为 `points: 0`，描述「图像nai-diffusion-5-full（仅当前浏览器会话）」——**根本没扣积分**
  - **结论**：**像素 ≤1,048,576（1024×1024）且 步数 ≤28 且 张数 =1** → `cost: 0`，只吃共享能量。**832×1216 / 1216×832 / 1024×1024 三种标准图全部免费**
  - **三闸门互相独立**（易错点）：512×768 在 29 步收 12 分（小图不等于免费）；1024×1024 出 2 张收 60 分（尺寸合规不等于免费）；1024×1088 即便 10 步也收 15 分（少步不等于免费）
  - **能量政策原文**：`Eligible V5 requests consume reference units scaled by pixels and steps against 1MP / 23 steps / one image.`、`Only exhausted user energy falls back to the normal points price.`

  ### ② 代码与文档更正

  - **`NovelAIMe_MCP` 重写计价**：删除错误的 `OBSERVED_COSTS`（26/17）；新增 `FREE_ENVELOPE` / `isFreeEligible()` / `buildCostRequestBody()` / `queryAuthoritativeCost()`；`estimateCost` 改为**异步并优先问权威端点**，桥接不可用才本地外推
  - **本 SKILL.md §4.2 整节重写**，并更正 §4.1 参数表（`steps`/`count` 标注包络）、§4.4 流程、工具说明
  - **验证**：10/10 组尺寸/步数/张数与权威值精确一致

  ### ③ 环境补充（同日实测）

  - **bsk 通道 B 需要三件事**：daemon + **显式 `bsk session start`** + 页面登录 novelai.me。只起 daemon 不建 session 时报「没有活跃的 bsk 浏览器会话」，这是此前 check_balance 反复失败的真因
  - **更正旧记载**：「bsk daemon 在 agent job 里起会被 Windows 拒绝（os error 5）」**已不适用**——bsk 0.3.1 实测可在后台 job 内启动成功（`in_job=Ok(true)`）
  - **`--browser` 必须用十六进制 INSTANCE id**（`bsk browsers` 查），用浏览器名 `edge` 会报 `not_found`
  - **已知缺陷**：`bridge.ts` 的 `cachedSession` 只写不失效，bsk 会话被回收后（空闲数分钟即发生）通道 B 永久不可用，**重建会话也无效**，须重启 MCP 进程

- **2026-10-09（第十一轮 · 韩网 935 张大样本语料反读，本轮）**：

  ### ① 素材与方法

  - **样本**：`（1984）韩网N5作品筛选整理9`，935 张（PNG 156 / WebP 779），V5 原图，以 NSFW 为主
  - **成果**：**391 张成功反读出完整参数**（余 544 张元数据被上传流程剥离，经尾部字节 + ASCII run 穷尽扫描确认无残留）
  - **方法**：纯本地二进制解析，**未依赖 spell.novelai.dev**——该网站做的也是解析嵌入元数据，本地等价且更快（935 张 < 3 秒）
  - **报告**：`kr-n5-corpus-analysis.md`；原始语料 `kr_corpus.jsonl`（（本地存档））

  ### ② 本轮修正的认知

  | 项 | 原认知 | 本轮证据 |
  |---|---|---|
  | **大倍数负强调** | 「`-5::` 会崩坏」（2026-08-25 镜像路径实测） | 🔴 **反证**：391 张中 92.8% 用负强调，`-5`(63张) / `-6`(24张) 大量稳定出图 → **崩坏应归因旧镜像通道，非 V5 限制** |
  | **UC 长度** | 五层模板，未给长度预期 | 中位 **1112 字符 ≈ 正面的 2 倍**，上限放宽到 800–1200 |
  | **画师数与 CFG** | 「多画师 3.5-4」 | 实测：0 画师 CFG 6.0 / 1-2 画师 **4.0** / 5+ 画师 **5.0**；画师越多 CFG 越要降，但 **1-2 位时最低** |
  | **cfg_rescale** | 未量化 | 316/391 为 0；启用者（75 张）集中 CFG ≥6 或画师 ≤2 → 印证是高 CFG 补偿手段 |
  | **多语言** | 已知中/日可用 | 🆕 **韩文 36.1% 实测有效**（141/391），0% 日文/中文 → 不是日语专属，是通用多语言能力 |
  | **参数推荐** | 本机实测 | ✅ **独立样本交叉验证**：steps 23 / CFG 5.0 / k_euler_ancestral / karras(100%) / 832×1216 全部吻合 |

  ### ③ 本轮新增能力（已写入正文）

  - **§1.2**：`draw body like artist:X` 人体定向借用语法（44.5% 使用率）+ 四层画师串标准范式 + 权重实测区间 0.05–2.0 + 画师数×参数联动表
  - **§1.5**：UC 长度策略修正 + 37 项核心 UC token + 标准 UC 头 + 画师黑名单（`xinzoruo`/`milkpanda`）+ `0::tag::` 零权重占位法等进阶写法
  - **§1.6**：cfg_rescale 建议 + 韩网 391 样本参数交叉验证表 + **步数定位纠正**（892 张双合集实证：天花板是 28 不是 23；23–25 为产出甜点区；步数是画风族常量并与 CFG 联动；低步数是刻意风格选择）
  - **§1.8**：负强调配置表（按症状取用）+ 多语言混用规则 + NSFW 复合镜头词串
  - **§4.6**：🆕 **本地批量反读技术**（WebP EXIF 三坑、字段映射、残留判定）
  - **`v5-confirmed-artist-strings.md`**：新增「🇰🇷 韩网社区串」3 条（173/13/60 张复用，逐字冻结，标注为外部语料未本机验收）

## 2026-12-09 V5 核对来源

- 官方模型与多角色分工：https://docs.novelai.net/en/image/models/ 和 https://docs.novelai.net/en/image/multiplecharacters/
- 官方 Effort 限制：https://docs.novelai.net/en/image/effort/
- 11 月参考功能更新覆盖上面的 9 月历史记录：https://blognew.novelai.net/precise-reference-v5/
- 社区作品元数据拆解（10 张，含 V4.5；取构图与材质经验）：https://github.com/Tsukumi233/novelai-skills/blob/main/skills/novelai/references/prompt-patterns.md
