# NanoGPT 三维网络与优化过程

从 Record 1 到 Record 50 中选取 10 个代表版本，用可旋转的三维模型展示 NanoGPT 的网络结构。通过 9 组前后对照，可以逐项查看哪些结构或算子发生了变化，以及对应训练日志中的耗时差异。

## 打开网页

**[在线打开三维可视化](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/)** · [直接查看 R17 的优化过程](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/#017-change-1)

[下载项目压缩包](https://github.com/AtwoodDeng/AI-NanoGPT-Visualizer/archive/refs/heads/main.zip) 并解压，用浏览器打开 `index.html`。页面可以离线运行，无需安装 Python、下载模型权重或启动服务器。

## 从哪里开始

1. 在 **整体架构** 选择 R1。拖动旋转、滚轮缩放，点击模块查看张量形状和参数量。按空格播放前向传播演示。
2. 双击一个 Transformer Block 进入 **Block 内部**。用左右方向键遍历计算步骤，点击 **查看源码** 对照对应的 Python 代码。
3. 切换到 R17 的 **优化过程**，逐项观察注意力窗口、跨层跳连和值嵌入的变化。再选择带闪电标记的 R17 优化版，查看同一版本在 NPU 上的实现变化。

## 如何理解耗时

数据来自 8 张 Ascend 910C 的历史训练日志。跨版本比较采用首次观测到验证损失 ≤ 3.28 的用时，同编号原版与优化版比较完整训练用时。一个版本可能包含多项调整，显示的收益属于整组改动。

R1 的用时按末尾 19 步的平均耗时估算。R1 和 R2 的验证结果仅统计主进程。

## 来源

模型结构、源码节选和日志数据来自 [SLAI/modded-nanogpt-npu](https://atomgit.com/SLAI/modded-nanogpt-npu) 的 `records/track_1_short_npu` 目录。原始项目为 [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)。随附的 [MIT 许可](LICENSE) 保留了上游版权声明。
