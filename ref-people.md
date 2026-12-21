# 多人互动、属性归属、角色框 §1.4、1.9

> 按需查阅的历史示例与记录。原文中的参数和强制措辞仅适用于对应样本。当前出图以 [主说明](SKILL.md) 和本机工具为准。

## 1.4 多角色 & 互动（V5 标志能力）

**数量标签**：官方明确应放在 base（如 `2girls, 2boys`），每个角色框只写 `girl`、`boy` 或 `other`，不要带数字。不要把人数标签移到 UC 作为默认方案；若需要禁止多出角色，应将其作为本地/社区实验的可选补丁，并验证是否与目标人数或场景冲突。

**递伞例子**（全局正面先写清动作归属）：
- Base：`2girls, medium shot under a station awning. The girl on the left hands a folded umbrella to the girl on the right; the receiver reaches for the handle.`
- 左框：`girl, blue hair, white cloak`；右框：`girl, short brown hair, yellow raincoat`。
- 若交接对象仍串，才在对应角色框各补一个短语，如 `offering the umbrella` / `receiving the umbrella`。不要把两个人的衣服或整段交接动作混成共享角色词。

**站位模式（V5 = 自由连续坐标，两种，用 MCP 时对应参数）**：
| 模式 | 网页端 | MCP | 效果 |
|---|---|---|---|
| **AI's Choice** | 角色框下 AIC 开关**开** | `aic: true` 或全部角色不传 center | use_coords=false，模型自由排布 |
| **自由坐标** | AIC 开关**关** + 画布上直接拖放角色 | 传 `center_x/center_y`（0-1 连续值） | use_coords=true，按坐标构图 |

- 官方页面说明 V5 重做了角色定位；V4/V4.5 自定义定位仍受 5×5 网格限制。V5 的连续坐标、坐标归一化范围和锚点约为肩部，是客户端实现/社区教程的观察，使用时不要当成官方精确几何保证。
- **AIC/自定义定位**：界面和 API 都提供自由选择/位置控制；本地 MCP 将未传坐标视作 AIC、传坐标视作 custom，但这是本地实现约定，不能直接等同于所有客户端的内部行为。
- **多人定位**：先让角色框顺序与画面阅读顺序一致，再用自然语言强化左右/前后/高低关系；官方明确提示顺序通常影响从上到下、从左到右的落位。
- 容量口径：官方模型页明确支持最多 **22 个 distinct characters**；实际界面/实现可能允许更多角色框（常见说法是 32），但 32 不是当前官方模型页的能力承诺。4-6 人通常更容易控制，表情等小特征可能互渗；这是社区/本地经验，不是成功率保证。
- 参考实现语义（nekoai 源码）：**任一角色非 AIC 时 use_coords=true**；全部 AIC 时 false
- 反读源码注意：**反读记录会省略坐标/位置信息**（Simplified 视图不显示），三排站位可能是坐标而非 AIC——分析反读时别漏

## 1.9 角色框写法模板（三个梯度）

```text
① 纯身份（14 人群像，base 补姿势）：
   sakuraba ema / girl, natsume an-an / girl, jogasaki noah ...

② 身份+细节（单人/双人精美图）：
   girl, teenage, blonde hair, gradient hair, purple eyes, choker, large breasts, cleavage, star hair ornament, wet, smile, :d, sitting, knee to chest, breast press

③ 互动剧本（情侣/多人剧情）：
   girl, tsukishiro_yuki, hugging another, white pajamas, licking another's face, meaningful smile
```
