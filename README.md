# NanoGPT 三维网络与优化过程

**简体中文** · [English](README.en.md)

从 Record 1 到 Record 50 中选取 10 个代表版本，用可旋转的三维模型展示 NanoGPT 的网络结构。通过 9 组前后对照，可以逐项查看哪些结构或算子发生了变化，以及对应训练日志中的耗时差异。

## 打开网页

**[打开中文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn)** · [Open in English](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en) · [改动历史与用时分析](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#002-history-main) · [R17 的优化过程](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-change-1)

点击右上角的 **EN / CN** 切换英文或简体中文，模型视角和当前选择会保留。浏览器会记住手动选择的语言。分享时可以直接复制地址栏链接，例如 [R17 值嵌入英文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-2)。没有语言参数和已保存偏好时，页面默认显示中文。源码节选保留原文。

[下载项目压缩包](https://github.com/AtwoodDeng/AI-NanoGPT-Visualizer/archive/refs/heads/main.zip) 并解压，用浏览器打开 `index.html`。页面可以离线运行，无需安装 Python、下载模型权重或启动服务器。

## 从哪里开始

1. 在 **整体架构** 选择 R1。拖动旋转、滚轮缩放，点击模块查看张量形状和参数量。按空格播放前向传播演示。
2. 双击一个 Transformer Block 进入 **Block 内部**。用左右方向键遍历计算步骤，点击 **查看源码** 对照对应的 Python 代码。
3. 切换到 R17 的 **优化过程**，逐项观察注意力窗口、跨层跳连和值嵌入的变化。再选择带闪电标记的 R17 优化版，查看同一版本在 NPU 上的实现变化。

## 改动历史

点击一行查看改动前后的用时、差额、可能原因和日志来源。可以按版本、节省时间或降幅排序。方向键切换记录，手机上再次点击当前行可收起详情。

| 对照 | 范围 | 计时方式 |
|---|---|---|
| [NPU 主线](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-history-main) | 29 个版本，28 组对照 | 相邻有记录版本首次观测到验证损失 ≤ 3.28 的平均训练用时 |
| [NPU 同号优化](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-history-opt) | 20 组对照 | 同一编号、相同总步数的完整训练用时 |
| [H100 全记录](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#009-history-gpu) | R1–R50，49 组对照 | 上游短赛道榜单，R22 使用 R21 重测基准，R50 使用 12 份训练日志的均值 |

NPU 记录来自 8 张 Ascend 910C 上的 161 份日志，按运行摘要去重后保留 151 份。R1 用时按末尾 19 步的平均耗时估算。R1 和 R2 的验证结果仅统计主进程。

用时变化可以拆成两项。步数差乘两版平均步时，表示步数变化对应的时间。步时差乘两版平均步数，表示每步开销变化对应的时间。两者相加得到整组时间差。步时按平均累计用时除以平均步数折算，可能与日志排除预热后的 `step_avg` 不同。

当一个版本同时改变多处实现时，差额只能归到整组。页面把可能原因和单独记录的实验结果分开列出。例如 [R9 的逐项实验](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#009-history-gpu) 说明了单步开销提高时，短训练如何仍能达标。

如需从本地上游仓库重新提取两组 NPU 汇总及 H100 榜单，运行 `python tools/refresh_records.py ../Project`。脚本读取 `records/` 以及导入提交 `2a69b9fa` 的 README，只更新网页内嵌的计时数据。运行网页本身不需要此脚本。

## 来源

模型结构、源码节选和日志数据来自 [SLAI/modded-nanogpt-npu](https://atomgit.com/SLAI/modded-nanogpt-npu) 的 `records/track_1_short_npu` 目录。原始项目为 [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)。随附的 [MIT 许可](LICENSE) 保留了上游版权声明。
