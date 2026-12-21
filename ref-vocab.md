# V5 标签、文字、负强调和多语言 §1.7

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 1.7 V5 新标签体系（社区+实测）

**复杂度标签（V5 新增，极实用）**：
```
low complexity / medium complexity / high complexity / ultra complexity
```
- `high complexity`、`low complexity`、`medium complexity`、`ultra complexity` 是发布后社区/教程反复使用的 V5 控制写法；目前没有官方页面给出完整强度曲线。先把它当可测试的复杂度提示，不要保证一定提高细节。

**V5 可测试标签**：`depthness`、`attractive male`、`transparent background`、`has alpha`、`alpha transparency`、`fake transparency` 等来自社区/本地实测；不要把它们都当作官方标签定义。`meta:novel era`、`meta:golden era`、`visual novel art/bg/cg/chibi/sprite`、`png` 等属于观察值，效果应自行验证。

**透明背景（V5 原生 alpha，立绘/贴纸/素材）**：
- 生成提示可尝试 `transparent background` / `has alpha` / `alpha transparency`；当前网页/客户端也可能提供 TransparentBG 开关。标签、开关和 API 字段的关系以当前客户端为准，不宣称固定的“二选一”规则。
- `fake transparency` 常用于画“棋盘格假透明”效果；它不是实际 alpha 通道，属于社区/本地经验标签。
- 当前 API 实现可用 `straight_alpha` 与 `tag_hint_transparent_background` 请求透明输出；PNG/RGBA 是格式层注意事项，JPG 通常不保留 alpha。
- ⚠️ **镜像路径注意**：该路径默认返回 RGBA 容器（未开透明时 alpha 全 255），真正挖洞由透明开关/标签驱动；且**透明生成与多画师权重梯度串存在崩坏交互**（见 1.2 分级②）——透明图 base 用画风词直述最稳
- 立绘配方参考：`faux figurine, ultra complexity, thick lineart, transparent background, -3::realistic::`（单层轻负强调安全；若加画师请 ≤2 位并先看首图）

**文字渲染**（V5）：
- 中/日/英皆可：`text, english text` / `text, chinese text` / `text, japanese text`；这是官方模型/文字页明确能力
- 末尾 `Text: 你要的文字`（**必须放整个 base prompt 最末**——其后出现的任何内容都会被画进图里）；多段文字用空行分隔
- 官方长度：V5 Full **≤750 字符**，V5 Curated **≤374 字符**，均包含空格和换行；V4/V4.5 为 **≤118 字符**。不要把字符上限写成 token 上限。
- 字体/样式可用自然语言前置描述；角色框内也可写 `Text:`，但官方说明把文字放在 base prompt 通常更可靠
- 出不来短字 → 先关 Add Quality Tags（其中含 `no text`）；长文本不必机械关闭，按结果对照
- 网页端引号自动转 `Text:`、字体控制等属于当前网页实现/教程行为，不能替代“Text 必须位于 base 末尾”的规则

**V5 语言规则**：官方确认 V5 支持日语、英语、中文及其他多语言提示；社区通常仍建议关键动作、关系和 NSFW 描述先用英文做对照，因为公开资料没有充分的跨语言盲测。不要把“Qwen 分词器”写成官方事实。V5 适合自然语言长句描述布局/关系/光线，再用角色名、关键外观、构图和特殊能力标签做锚定；这是一条社区/本地实测工作流，不是唯一格式。

**中文自然语言**：V5 官方确认中文提示可用，但公开资料不足以证明“几乎完美”或普遍优于 tags。中文可以直接保留用于创意描述；遇到精确动作、多人关系、NSFW、角色锚点或失败复现时，建议提供英文版本做 A/B 对照，不要无依据承诺结果。
- **适合保留 tag/翻译层的场景**：①画师串与角色名 ②精确外观锚点 ③视角/景别/位置 ④文字渲染 `Text:` ⑤透明背景与 rating ⑥数值权重 ⑦精确元素清单。
- 结论：按需求分流：轻量场景可直接用中文 NL；高控制需求使用英文 NL + 少量标签锚定，并注明这是经验路线而非官方硬规则。

**NL 优先范式（本地小样本实测 + 社区教程建议）**：
本地曾在有限场景中对比「全英文 NL / 英文 NL+tag / 全 tag 组」，结果偏向前两者；公开资料没有足够独立、可复现的跨语言三组基准，因此不能称为普遍定律。当前可执行的默认路线是：
- **核心口径：构图用 NL 句子，元素用 tag**——布局/机位/关系/氛围/光线/动作写成英文自然语言；具体物件、外观精确属性、特殊能力用 Danbooru tag 锚定
  - ⚠️ **2026-09-11 校正：这条对「姿势」和「机位」不成立**——两者必须用 tag。实测：同样的块写成句子 3/3 把姿势画糊（多余一条腿、接不上的胯、腿数出三段），改成 tag 3/3 成功，换第二条画师串复现，合计 4/4；机位句子 3/3 压不低。安全边界：**离散事实（人数/体位/机位/景别/朝向/独立道具/种族体征）用 tag；关系与空间（归属/互动/占画幅/光影叙事/进行中的状态）用句子**。详见同目录 `v5-field-corrections.md` §1。
- **写法公式**：`[英文NL：场景+布局+机位+氛围] + [元素tag：物件/外观锚点/画师串/能力] + [rating]`
- **构成示例**（盲评胜出版）：
  ```
  base: In a bright and clean bar, a beautiful young woman with very long blue hair lies
        half-submerged inside a giant glass goblet, sparkling blue liquid and floating ice
        cubes around her, blurred bar counters in the background, bright transparent lighting
  + tag 元素：furina (genshin impact) 锚点、{{very long blue hair}}、heterochromia、upper body、rating:general
  ```
- **只在四类位置保留辅助 tag**：①视角/构图（shot scale、from above、looking at viewer、center 坐标）②关键外观锚点（`{{蓝发}}`/`{{异色瞳}}`/角色 tag + 括号权重）③画师串 ④特殊能力（text:/transparent/rating）
- 全 tag 组在复杂关系/空间布局/情绪传达上落后（方位、关系、光感被碎片化丢失），仅在简单单角色或高确定性元素时仍可用
- 代价边界：NL 流对「精确元素清单」（如 5 个指定物品各就各位）控制弱于全 tag——点名清单类场景仍需回到 tag 锚定
- 插件落地：V8 智能生图 system prompt 已按此口径改写（NL-FIRST + ANCHOR 四类），NL 创意模式/NSFW 创意聚焦同步（2026-08-31）
