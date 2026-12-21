# 反读原码、PNG 元数据与批量反读 §4.6

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 4.6 反读记录分析方法（用户提供「反读原码」时）

1. **逐项照抄**（`prompt` / UC / 角色框全部原样），不要「聪明地」增删——朋友的经验往往藏在细节里
2. **注意反读省略坐标**：Simplified 视图不显示 `center_x/center_y`；三排站位可能本来就是坐标而非 AI's Choice（若 AIC 复刻失败，改为显式坐标）
3. **拆解它写了什么**：风格／姿势／质量词的取舍、角色框粒度（纯身份 or 剧本 or 互动）、UC 层覆盖情况、权重梯度（谁在主导画风）
4. **复刻对比**：先用同参生成，再与参考图比对，按「关键动作」补齐差距

### 🆕 本地批量反读技术（2026-10-09 韩网 935 张实战验证，无需上传网站）

> NovelAI V5 原图把**完整参数 JSON** 写进文件元数据。spell.novelai.dev 之类网站在做的也是解析这些字段——
> **本地解析等价且更快**（935 张 < 3 秒），且对已剥离元数据的文件同样无能为力（不需浪费时间上传）。

**两种容器与承载位置**：

| 容器 | 承载位置 | 备注 |
|---|---|---|
| **PNG** | `tEXt` 块：`Title` / `Description`(正面词) / `Comment`(参数 JSON) / `Software` / `Source` | 早期导出格式 |
| **WebP** | RIFF **`EXIF` chunk** | V5 主流格式（本样本占 83%） |

**WebP EXIF 的三个必踩坑**（`PIL.Image.open(p).info` **读不到**，`getexif()` 也会漏）：

1. **必须剥离 `Exif\0\0` 前缀** —— RIFF EXIF chunk 内容是 `45 78 69 66 00 00` + TIFF 头，不是裸 TIFF
2. **大小端都有** —— TIFF 头可能是 `II`（小端）**也可能是 `MM`（大端）**，样本中两种混杂
3. **`UserComment`(0x9286) 位置不固定** —— 可能挂在**根 IFD**（多数），也可能在 **Exif SubIFD**（`0x8769` 指向）里

**稳健做法**：把根 IFD、`ExifOffset` 指向的 SubIFD、以及 `next IFD` 链**全部遍历**；图像数据（`VP8 `/`VP8L` chunk）用 `f.seek()` 跳过，只读 `EXIF` chunk。

**字段映射**：
```
EXIF 0x010D DocumentName     = "NovelAI generated image"
EXIF 0x010E ImageDescription = 正面 prompt（少数文件此处是 JSON 包装）
EXIF 0x0131 Software         = "NovelAI Diffusion V5 0ADF9AB7"
EXIF 0x9286 UserComment      = {"Comment": "<完整参数 JSON 字符串>"}
                                └─ 含 prompt / uc / steps / scale / seed / sampler /
                                   noise_schedule / width / height / cfg_rescale /
                                   v4_prompt.caption.char_captions（角色框正文 + centers 坐标）
```

**判断文件是否还有料**：`IEND`（PNG）/ RIFF 声明长度（WebP）之后若还有字节才算有尾部残留；再对整文件做 ASCII run 扫描找 `artist:` / `1girl` / `"prompt"` 等关键词。**无残留 = 上传重编码导致，不要再尝试别的工具**。

**已完成的大规模反读语料**：见 `kr-n5-corpus-analysis.md`（韩网 935 张，391 张成功反读）——内含完整结构规则、画师串、负强调配置表、UC 模板、参数分布，可直接作为 V5 提示词写作的实战依据。

---
