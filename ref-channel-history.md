> 历史资料，仅用于复查旧任务。当前参考图能力与路由请查 [主说明](SKILL.md) 和 [参数说明](ref-settings.md)。

# 旧接口存档，不能直接用于新请求

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 2026 年 9 月的接口环境

以下为旧版 MCP v2.0.0 的记录。

## 4.0 组件与双通道（自动路由，不需手工选）


| 通道 | 端点 | 鉴权 | 能力 |
|---|---|---|---|
| **A · 中转站 sdapi** | `https://api.novelai.me/sdapi/v1/txt2img` | `Basic base64("api:<uai_ token>")`（用户名固定 `api`） | 文生图，不需要浏览器 |
| **A2 · V5 精确参考 API** | `https://api.novelai.me/v1/ai/generate-image` | `Bearer <uai_ token>` | V5 Full / Curated 的角色、画风、服装参考可组合；无需 Web JWT 或浏览器 |
| **B · 网页 SSE** | `https://api.novelai.me/api/v1/generate-image/stream` | Web 登录 JWT（直连）或 bsk 已登录页面 | img2img / 多角色框 / Vibe / 原生透明背景 / V4.5 精确参考 |

**路由规则**：V5 Full / Curated 带 `character_references`、配置了 `NOVELAI_ME_API_TOKEN`，且请求中省略 Web 专属参数时，走 A2 开放 API，只使用 API Token。V4.5 精确参考或包含 Web 专属参数的请求走 B。普通文生图走 A。V5 `character_references` 可将角色、画风、服装多张图放在同一数组组合；`outfit` 映射到协议 caption `costume`。中转站 V5 payload 已实测三图组合返回 HTTP 200。

若 V5 精确参考报 Web Token 401，先看请求是否因 `quality_toggle` 等字段进入了 B。只需要精确参考时，去掉多余的 Web 专属字段，保留模型和参考图走 A2。

### 🔒 浏览器通道默认关闭（2026-09-30 旧客户端设置）

> **用户口径**：以后使用时**默认只加载能文生图的 API 通道**；进阶的操纵浏览器、登录页面**只有用户明确提到了才打开**。

因此通道 B **不再自动触发**，而是有一道默认关闭的闸门：

| | 默认 | 开启方式 |
|---|---|---|
| 通道 A（sdapi 文生图） | ✅ 开 | 无需操作 |

- **闸门位置**：`src/access.ts` + `bridge.ts` 的 `evaluate()` / `resolveSessionInner()`——这是所有浏览器访问的**唯一收口**，故网页分支的 `generate_image`、`check_balance`、包络外权威计价全部受控，无路径可绕过
- **触发闸门的参数**：`image` · `characters` · `reference_images` · `transparent_background` · `quality_toggle` · `model_mode`，以及 V4.5 的 `character_references`（V5 Full / Curated 且配置 `NOVELAI_ME_API_TOKEN` 时走 A2，不触发浏览器闸门）。
- ⚠️ **闸门检查在 `dry_run` 之前**——否则带 `characters` 的干跑会显示「0 积分、没问题」，真跑才被拦，属于误导（首版踩过，已修）
- ⚠️ **`allow_browser` 只在用户明确提到浏览器类能力时才传**（img2img / 角色框 / Vibe / 透明背景 / NSFW 与文字渲染所需的关质量标签 / 查余额）；默认不要传
- ✅ **改动已用真实 stdio JSON-RPC 验证**：默认态 `evaluate`/`resolveSession` 均被拦；`allow_browser:true` 与环境变量两条正向路径均放行；作用域退出即失效；真实出图确认通道 A 未受影响
- ⚠️ **需重启会话才生效**：2026-09-30 15:14 重建 dist，但当时进程 38508（14:11:56 启动）仍在跑旧构建——与下面 4.0 的「不热加载」同源

> 🔎 **站点自带完整 OpenAPI schema（免费的权威信息源）**：`GET https://api.novelai.me/api/v1/openapi.json`（用 `uai_` token 即可拉取）——113 个 schema、全部端点（含 `/sdapi/v1/*`、`/api/v1/generate-image/stream`、`/api/v1/upscale`、`/api/v1/calculate_cost`、会员／积分／订单等）。
> **要查参数真名、类型、默认值，先读它，不要靠试错去猜**——试错会真的出图并扣积分（2026-09-29 踩过：传错字段名不会被拒，字段被静默忽略，于是每次探测都真出了一张 832×1216 的图）。

## 4.1 generate_image 参数（v2.0.0）

| 参数 | 说明 | 通道 |
|---|---|---|
| `prompt` / `negative_prompt` | 正向 / 负向提示词。写法见 §1.1 三层分工与 §1.7 NL 优先范式 | 全部 |
| `model` | 9 个可选模型（见下） | 全部 |
| `width` / `height` | 像素，**64 的倍数**；默认 832×1216 | 全部 |
| `steps` / `scale` / `sampler` / `seed` | 默认 23 / 6 / `k_euler_ancestral`；V4.5 建议 28 / 6 / `k_dpmpp_2m`。⚠️ **≤28 步才在免费电量包络内** | 全部 |
| `count` | 张数 1–4。⚠️ **张数=1 才在免费电量包络内**（≥2 张即扣积分，如 1024×1024 出 2 张 = 60 分） | 全部 |
| `cfg_rescale` | 0–1，缓解高 Guidance 过饱和 | 全部 |
| `characters[]` | 角色框 `{prompt, negative_prompt, center_x, center_y}`；坐标 0–1 | **B** |
| `use_coords` | 坐标开关（AI's Choice 的反面）；有 `characters` 时默认 true | **B** |
| `image` + `strength` | img2img：本地路径 / base64 / data URL；`strength` 默认 0.7 | **B** |
| `reference_images[]` + `reference_strengths[]` | Vibe 氛围传递（多张时强度和建议 ≤1.0） | **B** |
| `character_references[]` | V5 Full / Curated 可混合角色、画风、服装参考；`type`: `character` / `style` / `character&style` / `outfit`，`strength` 默认 1、范围 0–5；`prefer_same_outfit` 可控制角色参考是否保留参考服装 | V5：**A2**；V4.5：**B** |
| `transparent_background` | V5 原生 RGBA 透明背景 | **B** |
| `quality_toggle` | 是否自动追加官方质量标签（网页端 Add Quality Tags），默认 true | **B** |
| `model_mode` | `anime` / `furry`，默认 anime | **B** |
| `allow_browser` | 🔓 **浏览器通道闸门，默认 false**（不传 = 只走 API 文生图，完全不碰浏览器）。`generate_image` / `check_balance` / `estimate_cost` 都有此参数。**仅在用户明确要求浏览器类能力时才传 true** | 闸门 |
| `dry_run` | **只估算积分，不生成、不写盘、不扣积分**（出图前先问价）。⚠️ 若同时需要通道 B，闸门检查先于本项执行 | — |

> ⚠️ `quality_toggle` 与 `model_mode` 是**网页通道专属字段**（来自站点 schema `AppGenerateImageParams.qualityToggle` / `AppGenerateImageRequest.model_mode` 顶层）。中转站 sdapi **不解析**它们（已用类型探针实测：传非法类型仍 200 静默放行），所以传这两个参数**必须**走通道 B——extension 的路由已按此实现。用途：按需使用质量标签开关。当前 MCP 只要收到 `quality_toggle` 就切到 B，`true` 和 `false` 都会触发；同时发送 V5 精确参考也一样。用 A2 时完全省略这个字段。用户只指定画师串（例如「社区 A」）时，原样把画师串加入正向提示词，省略历史样例里的质量开关。只有用户明确要求切换自动质量标签时才使用 B；兽人题材才切 `model_mode: furry`（误切会突然长兽耳，见 §1.6）。

**可用模型（sdapi 实测返回 9 个）**：`nai-diffusion-5-full`、`nai-diffusion-5-curated`、`nai-diffusion-4-full`、`nai-diffusion-4-curated-preview`、`nai-diffusion-4-curated`、`nai-diffusion-4-5-full`、`nai-diffusion-4-5-curated`、`nai-diffusion-3`、`nai-diffusion-3-furry`（可用采样器：`ddim, ddim_v3, k_dpm_2, k_dpm_2_ancestral, k_dpmpp_2m, k_dpmpp_2m_sde, k_dpmpp_2s_ancestral, k_dpmpp_sde, k_euler, k_euler_ancestral`）

**四个工具**：
- `list_models` —— 列模型／采样器／计费说明，**走通道 A、不花积分**（想省钱先调它）
- `estimate_cost` —— **估算积分消耗，不生成、不扣积分**。**优先问站点权威计价端点** `POST /api/v1/calculate_cost`（该调用本身免费）；桥接不可用时退回本地包络判断 + 线性外推（会标注 `source: local` 与 ±3 分误差警告）
- `check_balance` —— 查积分／套餐／会员有效期。sdapi 兼容层**没有账户端点**，只能经浏览器会话读 `/api/v1/profile/me`；桥接不可用时返回明确提示（不是报错），生图不受影响
- `generate_image` 的 `dry_run: true` —— 走完整参数解析与路由、然后只问价不出图（含 `image`/`reference_images` 时的额外成本提示）

## 4.2 计费：常规出图**不扣积分**（🔴 2026-09-29 用站点权威接口更正）

> ⚠️ **本节此前写的「V5 Full 26 积分/张、V4 Curated 17 积分/张」以及「基准单价 × 分辨率系数 × 步数系数」的公式，全部是错的**，已作废。那是把**包络外**的观测点误当成了基准价。用户 2026-09-29 指出后，用站点权威计价端点逐点扫描核实，**用户完全正确**。

**免费电量包络**：纯文生图**同时满足**下面三条时，服务端返回 `cost: 0`，只吃会员共享能量（V5 Pool），**不扣积分**：

| 闸门 | 免费上限 |
|---|---|
| 像素数 | ≤ **1,048,576**（= 1024×1024，含） |
| 步数 | ≤ **28** |
| 张数 | = **1** |

**所以 832×1216（竖图）、1216×832（横图）、1024×1024（方图）这三种标准分辨率都不扣积分**——这正是用户强调的那三张。

**三个闸门互相独立**，不是「小图就免」，也不是「少步就免」：

| 请求 | 权威 cost | 说明 |
|---|---|---|
| 832×1216 · 28步 · 1张 | **0** | 包络内（本环境默认参数） |
| 1216×832 · 28步 · 1张 | **0** | 包络内 |
| 1024×1024 · 28步 · 1张 | **0** | 恰在 1MP 边界，仍免费 |
| 1024×1088 · 28步 · 1张 | 33 | **略超 1MP 即收费** |
| 1024×1088 · 10步 · 1张 | 15 | 步数降到 10 也照收——**像素闸门独立** |
| 832×1216 · **29步** · 1张 | 30 | 多 1 步就收费 |
| 512×768 · 28步 · 1张 | **0** | 小图免费 |
| 512×768 · **29步** · 1张 | 12 | **小图同样怕多步**——步数闸门独立 |
| 1024×1024 · 28步 · **2张** | 60 | 尺寸合规也须单张——张数闸门独立 |
| 1024×1536 · 28步 · 1张 | 45 | 大图 |

**权威计价接口**（免费、不扣积分，但只认浏览器会话，`uai_` token 401）：
```
POST https://api.novelai.me/api/v1/calculate_cost
body: { action:"generate", input:"...", model:"nai-diffusion-5-full",
        parameters:{ width, height, steps, n_samples, ... } }
→ { "code":200, "data":{ "cost": 0 } }
```
**能量政策端点**：`GET /api/v1/novelai/v5-energy-policy`（同样只认浏览器会话）给出每人
`available_images`、每日补给率（首 30 天 11%/天、之后 14%/天），并载明官方口径：
> *"Eligible V5 requests consume reference units scaled by pixels and steps against 1MP / 23 steps / one image."*
> *"Only exhausted user energy falls back to the normal points price."*

即：**包络内先扣能量，能量耗尽才回落到积分计价**。

**积分流水实证**（`/api/v1/membership/points/records`）：本环境两张出图记录均为
`points: 0`、描述「图像nai-diffusion-5-full（仅当前浏览器会话）」——**根本没扣积分**。

**包络外的价格**：用权威接口问（免费）。本地兜底外推 `≈ 费率 × MP × (步数/28) × 张数`
（V5 费率 30、V4/V3 系 20）误差最大约 ±3 分，别当准数。

**先算钱仍是对的纪律**，只是结论常常是 0：出图前用 `estimate_cost` / `dry_run` 问一下，包络内会明确显示 0。

- ~~**降价曲线很陡**：832×1216 要 17 分，512×768 只要 7 分 → **先用小图试构图，满意再放大**~~
  → **已作废**（那是包络外不同档位的观测值，不能比较）。正确口径：**832×1216 / 1216×832 / 1024×1024 都免费**；512×768 也免费，**它 29 步才收 12 分**。「小图更省」在本站不成立
- **共享能量池**：包络内的请求走站点「共享能量」（站点顶部显示「V5 共享能量 x%」），**不扣积分**；能量耗尽才回落到积分计价（`fallback_note` 原文）。池空时服务端推 `event: error` +「当前所有账号暂时不可用」——属站点容量问题，稍后重试即可
- **放大有两条路**：① **网页侧独立端点 `POST /api/v1/upscale`**（`{image, width, height, scale}`，2026-09-29 由站点 schema 确认存在，旧结论"网页端没有放大功能"已作废）——但它在 `/api/v1/*` 下，**只认浏览器会话**，`uai_` token 拿不到，目前 extension 未接入；② **通道 B 的 img2img 低重绘**（`image` + `strength` 0.2–0.35 + 更大的 `width`/`height`），实测 512×768 → 1024×1536 人物/姿势/背景完整保留、细节明显增加。⚠️ **两者都是独立的第二次生成**，且放大目标若 >1MP 就**脱离免费包络、会扣积分**（如 1024×1536 = 45 分）
- 先验算再出图：`estimate_cost` 或 `generate_image` 的 `dry_run: true`（都免费）——包络内会明确显示 **0 积分**

## 4.3 中转站 sdapi 做不到的事（全部实测）

| 能力 | 结果 |
|---|---|
| img2img | `POST /sdapi/v1/img2img` → **404**（SillyTavern 接同一套 sdapi，所以它的图生图也会撞同样的 404） |
| Hires. fix（`enable_hr`） | **400** `{"detail":"首版暂不支持参数: enable_hr"}`（显式拒绝，不是静默忽略） |
| 放大 / Enhance（sdapi 侧） | `extra-single-image`、`extra-batch-images` → 404；`GET /sdapi/v1/upscalers` 返回**空数组** |
| **放大（网页侧）** | ⚠️ **2026-09-29 更正**：站点有独立端点 `POST /api/v1/upscale`（`{image, width, height, scale}`）——「网页端没有放大功能」的旧结论已被 schema 推翻；但它在 `/api/v1/*` 下，**只认浏览器会话**，`uai_` token 拿不到 |
| ControlNet / LoRA / scripts | 不存在 |
| **`init_images` 塞进 `txt2img`** | ⚠️ **静默忽略**——不报错，输出与输入图无关，最容易误判成"图生图生效了" |

> ⚠️ **sdapi 的字段白名单远比想象窄（2026-09-29 类型探针实测）**：`/sdapi/v1/txt2img` 的请求体在 schema 里是 `additionalProperties: true` 的**自由对象**，服务端只解析少数几个字段，其余**一律静默忽略**。
> - **会被解析**（传非法值 → 400 报错）：`prompt`、`negative_prompt`、`width`、`height`、`steps`、`cfg_scale`、`sampler_name`、`seed`、`batch_size`、`n_iter`、`save_images`、`override_settings`、`cfg_rescale`
> - **会被静默忽略**（传非法类型仍 200）：`qualityToggle`、`quality_toggle`、`model_mode`、`dynamic_thresholding`、`skip_cfg_above_sigma`、`noise`、`ucPreset`、`params_version`
> - 判别手法（免费）：给候选字段传**非法类型**，400 = 被解析，200 = 被忽略。判据已用 `zzz_totally_unknown_field`（阴性）与 `width=33` / `steps="abc"`（阳性）双向对照过
> - ⚠️ **别用"同 seed 出图是否一致"来判断字段是否生效**：站点**同 seed 不可复现**（同参数连跑 3 次得到 3 个不同哈希），该判据在本站无效
> - ⚠️ 探测时**先用免费手段**：`/api/v1/openapi.json` 是站点自带的完整 schema（113 个 schema、全部端点），能直接读出字段真名与类型，不要靠试错去猜（试错会真的出图并扣积分）

## 4.4 流程（用户要作图时）

1. **确认需求**：角色／场景／动作、尺度（SFW / NSFW 等级）、画风（有无参考资料）
2. **选模型**：默认 V5 Full；涉及参考图时核实当前通道是否支持所需参考类型。
3. **先算钱**：`list_models` 看单价（免费）；需要看余额时 `check_balance`（要浏览器会话）
4. **组装**：V5 按第一部分选择适合场景的写法。留意用户指定的画风、裁切和交付用途。
5. **调用一次，严禁并发**；两次生成之间不要连点
6. **交付**：给出保存路径与参数；默认**不**自动放大、不自动追加出图（除用户明确要求）
7. **失败处理**：遇限流/429 **不要循环重试**，拉长间隔再试；失败时先报告并记录参数（模型/尺寸/步数/seed/sampler）

## 4.5 硬约束（都是踩出来的）

- **bsk 一个 session 同时只允许一条命令**，并发返回 `session already has an unfinished command`（exit 4）；桥接层用 promise 链串行化并对该错误重试 4 次
- **图片 base64 动辄 500KB+，不能当 `bsk evaluate` 参数**（`ENAMETOOLONG`）→ 用 `127.0.0.1` 上的临时 HTTP 服务让页面自己取图
- **网页 API 的 `image` 字段必须裸 base64**，带 `data:image/png;base64,` 前缀会报 `40001 Invalid image format`
- **SSE 只有 `final` 事件是成品图**；`progress` / `final_preview` 是低质量预览，不能当输出
- **`final` 可能是 WebP**（预览是 JPEG）→ 按魔数嗅探 MIME，别写死 PNG
- **网页通道不返回 seed** → 存图文件名改用时间戳，否则同提示词重复生成会互相覆盖（通道 A 有 seed）
- **限流纪律**：旧通道曾实测 `429 Concurrent generation is locked`——间隔 85s／95s 仍被拒、**等 180s 才通过**（疑似同账户其它客户端在生成时锁更久）；积分站的限流阈值尚未单独实测，遇到限流按同样纪律处理：**不连点、拉长到 2–3 分钟**
- 网页通道要求 bsk daemon 在**独立终端**运行（在 agent 会话里起会被 Windows 拒绝：`cannot start an independent Windows daemon ... os error 5`）
