# NanoGPT 三维网络与优化过程

**简体中文** · [English](README.en.md)

用可旋转的三维模型探索 NanoGPT 的网络结构。网页收录了上游 Record 1–50 中的 10 个代表版本和本地实验 Record 51，可以逐层查看源码、对比算子实现和训练用时。

## 打开网页

**[打开中文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn)** · [Open in English](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en) · [改动历史与用时分析](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#002-history-main) · [R17 的优化过程](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-change-1)

点击右上角的 **EN / CN** 切换英文或简体中文，模型视角和当前选择会保留。浏览器会记住手动选择的语言。分享时可以直接复制地址栏链接，例如 [R17 值嵌入英文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-2)。没有语言参数和已保存偏好时，页面默认显示中文。源码节选保留原文。

[下载项目压缩包](https://github.com/AtwoodDeng/AI-NanoGPT-Visualizer/archive/refs/heads/main.zip) 并解压，用浏览器打开 `index.html`。页面可以离线运行，无需安装 Python、下载模型权重或启动服务器。

## 从哪里开始

1. 在 **整体架构** 选择 R1。拖动旋转、滚轮缩放，点击模块查看张量形状和参数量。按空格播放前向传播演示。
2. 双击一个 Transformer Block 进入 **Block 内部**。用左右方向键遍历计算步骤，点击 **查看源码** 对照对应的 Python 代码。
3. 切换到 R17 的 **优化过程**，逐项观察注意力窗口、跨层跳连和值嵌入的变化。再选择带闪电标记的 R17 优化版，查看同一版本在 NPU 上的实现变化。

## Record 51 · 本地 NPU 实验

R51 是本项目给 `WorkSpaceNPU` 实验使用的编号。[三维模型](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-model-5) 展示通过验收的 P2 版，沿用 R50 原版的 11 层结构。实验使用 4 张 NPU、8 个进程，单独与本地运行的 R50 原版比较。

- [优化过程](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-1) 展示 P1 如何复用文档边界、优化归一化、旋转位置编码和 ReLU²。六项合计节省 25.41% 的训练时间，现有实验无法分离各项的节时贡献。[P2 分块交叉熵](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-8) 在 P1 基础上再省 23.36%。按三个随机种子的均值计算，P2 相对原版将纯训练用时从 1,107.21 秒缩短至 632.93 秒，降幅 42.84%，峰值分配显存降低 38.01%。
- [P456 候选版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-12) 将 P4 的损失计算、P5 的注意力门控和 P6 的残差混合梯度优化组合起来。单独一次配对全训中，P456 比同场 P2 省时 5.41%，峰值分配显存增加 6.77 MiB，未通过显存验收。

### 逐项看算子优化

选择一项改动后，可以切换计算示例、前后对照、源码对照和实测依据。点击文件名可查看原始行号。

| 讲解 | 建议尝试 |
|---|---|
| P1 · [文档边界](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-2) · [原生归一化](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-3) | 切换输入，查看 10 层复用的文档边界。再看 33 次独立归一化如何共用两种宽度的常量。 |
| P1 · [原生 RoPE](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-4) · [旋转表](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-5) | 将角度调到 90°，检查旋转方向，再观察扩窗时如何更新两张表。 |
| P1 · [残差与归一化](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-6) · [编译 ReLU²](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-7) | 跟踪两路梯度，检查第 7 层的例外，再切换 S、M、L 查看张量大小。 |
| [P2 · 分块交叉熵](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-8) | 用四个词的算例验证全词表分母，观察反向如何重算概率。 |
| [P4 · 归约与反向融合](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-change-9) | 对照七个部分和的读取方式，追踪梯度如何传回 logits。P4 单独短测整步省时 4.29%–4.46%，分配峰值持平。 |

## 改动历史

点击一行查看改动前后的用时、差额、可能原因和日志来源。上游记录可以按版本、节省时间或降幅排序。方向键切换记录，手机上再次点击当前行可收起详情。

| 对照 | 范围 | 计时方式 |
|---|---|---|
| [NPU 主线](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-history-main) | 29 个版本，28 组对照 | 相邻有记录版本首次观测到验证损失 ≤ 3.28 的平均训练用时 |
| [NPU 同号优化](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-history-opt) | 20 组对照 | 同一编号、相同总步数的完整训练用时 |
| [H100 全记录](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#009-history-gpu) | R1–R50，49 组对照 | 上游短赛道榜单，R22 使用 R21 重测基准，R50 使用 12 份训练日志的均值 |
| [R51 本地实验](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn#051-history-lab) | 原版、P1、P2 与后续候选 | 全训比较 2,090 步纯训练用时，短测按 S、M、L 三档比较步时 |

上游 NPU 记录来自 8 张 Ascend 910C 上的 161 份日志，按运行摘要去重后保留 151 份。R1 用时按末尾 19 步的平均耗时估算。R1 和 R2 的验证结果仅统计主进程。

用时变化可以拆成两项。步数差乘两版平均步时，表示步数变化对应的时间。步时差乘两版平均步数，表示每步开销变化对应的时间。两者相加得到整组时间差。步时按平均累计用时除以平均步数折算，可能与日志排除预热后的 `step_avg` 不同。

当一个版本同时改变多处实现时，差额只能归到整组。页面把可能原因和单独记录的实验结果分开列出。例如 [R9 的逐项实验](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#009-history-gpu) 说明了单步开销提高时，短训练如何仍能达标。

如需从本地上游仓库重新提取两组 NPU 汇总及 H100 榜单，运行 `python tools/refresh_records.py ../Project`。脚本读取 `records/` 以及导入提交 `2a69b9fa` 的 README，只更新上游计时数据。R51 的源码节选和实验汇总以独立快照嵌入网页。运行网页本身不需要此脚本。

## 来源

R1–R50 的模型结构、源码节选和 NPU 日志数据来自 [SLAI/modded-nanogpt-npu](https://atomgit.com/SLAI/modded-nanogpt-npu) 的 `records/track_1_short_npu` 目录。R51 来自本地 `WorkSpaceNPU` 的训练代码和实验报告。原始项目为 [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)。随附的 [MIT 许可](LICENSE) 保留了上游版权声明。
