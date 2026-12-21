# V4.5、V4、V3 及旧版参考 §2

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

# 第二部分：V4.5 兼容知识（用户指定 V4.5 或旧模型时使用）

> **V4.5 在 V5 时代的定位**：官方 Subscription 页明确 V4.5 及更早模型仍可在 Opus 条件下免费生成；V5 受独立 usage limit 约束。V4.5 仍适合草稿、参考图或特定旧工作流，但“免费不限量”“唯一归属地”和固定迁移路径都要以当前账户与 UI/API 验证。

## 2.1 V4.5 基础（官方 2026-07-31 核对版）

**与 V5 的核心差异（V4.5 思维）**：
- **T5 分词器**：不支持 Unicode（emoji/日文/中文），必须英文
- Prompt 上限 **~512 T5 tokens**（base+角色框合计）
- **画师权重极高**——画师标签是决定画风的关键，`0.7::artist_name::` 混合
- 多角色**上限 6 人**；AI's Choice 同样适用（V4.5 是 5×5 网格）
- 官方推荐：Steps 28 / CFG 5-6（多画师 3.5）/ DPM++ 2M 或 Euler Ancestral
- 官方内容：`location`、`fur dataset`（V4+）、`background dataset`（V4.5+）为 dataset 标签，放 base 最前
- 重命名标签表（因 `|` 被多角色占用）：`v`→`peace sign`、`double v`→`double peace`、`|_|`→`bar eyes`、`:|`→`neutral face` 等

**Add Quality Tags 官方追加**：
| 模型 | 追加 |
|---|---|
| V4.5 Full | `location, very aesthetic, masterpiece, no text` |
| V4.5 Curated | `location, masterpiece, no text, -0.8::feet::, rating:general` |
| V4 Full | `no text, best quality, very aesthetic, absurdres` |
| V4 Curated | `rating:general, amazing quality, very aesthetic, absurdres` |
| Anime V3 | `best quality, amazing quality, very aesthetic, absurdres` |
| Furry V3 | `{best quality}, {amazing quality}` |

**UC 预设（V4.5 官方完整列表）**：Heavy/Light/Furry Focus/Human Focus 四档（V4.5 Full 与 Curated 文案见上面原文；注意 ucPreset 语义：0=无/1=Light/2=Heavy/3=Furry·Human Focus）

**V4.5 多角色官方语法**：
- 数量标签进 base（`2girls, 2boys, outdoors`），角色框写 `girl/boy/other`
- 动作标签：`source#hug`（主动）、`target#hug`（被动）、`mutual#hug`（互相）——V5 中已可用自然语言 `hugging another` 替代，V4.5 仍用此标签
- 位置：AI's Choice 开=自由；关=5×5 网格
- `|` 语法：`base | girl, xxx | girl, yyy`，**不能与角色框混用**

**图生图（V4.5 官方）**：默认 Strength=0.7；Strength+Noise 都最小 ≈ 原图完美复刻（Enhance 原理）；文生图可直接参考官方流程：低 Steps 找构图 → Enhance 细化

## 2.2 V4.5 的 Precise Reference（下列参数仅描述旧版）

- 上传角色图即可复现角色；参考图建议全身站立、中性姿势、干净背景；自动适配 1024×1536 / 1472×1472 / 1536×1024 画布
- Character / Style / Character & Style 三种；**Strength 接近 1 更贴合参考**（过高让表情姿势过度相似）；**Fidelity=1 参考更强势**（难以 prompt 覆盖）；可输入负值
- **多张角色参考会融合成一个角色**（官方限制）；与 Vibe Transfer **互斥**
- 费用：旧版 V4.5 价格以当前 UI 显示为准；历史固定价记录已被官方后续计价修正覆盖。V5 参考图费用见 §1.6（官方每张 5 Anlas）。
- 制作参考图推荐标签：`multiple views` + `turnaround` + `reference sheet` + `no text` + `cropped shoulders` + `expressions`

## 2.3 Vibe Transfer（旧模型流程；V5 支持状态待端到端官方复核）

- 上传输入图做风格迁移；Reference Strength 越接近 1 越贴参考（太强会忽视 prompt）
- **总建议和 ≤1.0**；Normalize Reference Strengths 自动归一化
- Information Extracted：默认即可；降低会先丢高频信息（纹理），保留构图
- 历史客户端记录有 16 张上限、编码计价等细节；具体版本与费用按当前官方页面/客户端核实
- 2026-09-14 的计价接口返回只能证明报价路径接受模型 ID，不能独立证明 V5 参考图编码和生成全链路可用；本技能不将其作为 V5 支持证据

## 2.4 V3 及以下（Anime V3 / Furry V3 / V1/V2）

- **CLIP/SDXL 系**：Kanji 汉字自动转英文标签；中文/日文直接写
- **末尾标签影响更强**：越靠前越强（与 V4+ 不同）
- Prompt Mixing（仅 V3）：`cat|frog`、`cat:1|happy:-0.2`；`|` 在 V4+ 变为多角色分隔
- Prompt Editing：`[from:to:when]`（默认支持 V3，V4/V4.5 原生）；轮转标签 `[a|b|c]`
- **老五样**（NAI3 画师串）：`[artist:ningen_mame], artist:ciloranko, [artist:sho_(sho_lwlw)], [[tianliang duohe fangdongye]], [[artist:rhasta]]`
- Furry 模式：`fur dataset` 开头
- Clip Skip=2 仅 V1/V2/SD1.5；V3+ 不需要

---
