# NanoGPT 3D Visualizer

[简体中文](README.md) · **English**

Explore 10 NanoGPT implementations from upstream Records 1–50 and the local Record 51 experiment. Rotate the network, step through a Transformer block, or compare operator changes against training times.

## Open the viewer

**[Open in English](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en)** · [打开中文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn) · [Change history](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#002-history-main) · [R17 walkthrough](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-1)

Choose **EN / CN** in the top right to switch languages without losing the camera angle or current selection. The browser remembers your choice. A link with `?lang=en` or `?lang=cn` opens in that language. With no language in the link and no saved preference, the viewer opens in Chinese. Python excerpts retain their original text.

To work offline, [download the ZIP](https://github.com/AtwoodDeng/AI-NanoGPT-Visualizer/archive/refs/heads/main.zip), extract it and open `index.html` in a browser. The viewer needs no Python installation, model weights or web server.

## Explore the model

1. Select R1 in **Overview**. Drag to rotate, scroll to zoom and click a module to see tensor shapes and parameter counts. Press Space to play the forward pass.
2. Double-click a Transformer block to open **Block**. Use the left and right arrow keys to follow the computation. Choose **Source** to see the corresponding Python code.
3. Open **Changes** for R17 to explore skip connections, [value embeddings](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-2) and sliding attention windows. Select the R17 variant marked with a lightning bolt to inspect its NPU optimizations.

## Record 51 · Local NPU experiments

R51 is this project's label for the `WorkSpaceNPU` experiments. The [3D model](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-model-5) shows P2, the implementation that passed validation. It keeps the original R50 architecture with 11 blocks. These experiments used four NPUs and eight processes, with a local run of the original R50 as the baseline.

- The [walkthrough](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-1) shows how P1 reuses document boundaries and optimizes normalization, rotary embeddings and ReLU². The six changes together cut training time by 25.41%. The logs do not isolate their individual savings. [P2 tiled cross-entropy](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-8) cut a further 23.36% from P1. Across three seeds, P2 reduced mean training time from 1,107.21 to 632.93 seconds (42.84%) and peak allocated memory by 38.01% relative to the original.
- The [P456 candidate](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-12) combines changes to the loss computation (P4), attention gates (P5) and residual mixing gradients (P6). In a separate single-seed comparison, it took 5.41% less training time than the paired P2 run. Peak allocated memory rose by 6.77 MiB, so P456 missed the memory target.

### Explore the operator changes

Switch between examples, before-and-after diagrams, code and measurements. Select a file name to inspect the original line numbers.

| Walkthrough | Try this |
|---|---|
| P1 · [Boundaries](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-2) · [RMSNorm](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-3) | Switch inputs to inspect the boundaries shared by 10 layers. See how 33 standalone normalization calls reuse two scale vectors. |
| P1 · [Native RoPE](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-4) · [Rotary tables](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-5) | Set the angle to 90° to check the direction. See how window growth updates both tables. |
| P1 · [Add and normalize](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-6) · [Compiled ReLU²](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-7) | Trace both gradient paths, inspect the exception in block 7 and switch tensor sizes. |
| [P2 · Tiled cross-entropy](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-8) | Check the shared denominator in a four-word example and follow probability recomputation in backward. |
| [P4 · Reduction and fused backward](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-change-9) | Compare how the seven sums are read and trace the gradient back to logits. P4 alone reduced short-test step times 4.29–4.46% with unchanged peak allocation. |

## Read the timing data

In **History**, select a row to inspect the before and after times, the difference, possible reasons and source logs. Sort upstream results by record, seconds saved, percentage reduction or seconds added. Navigate with the arrow keys. On phones, tap the selected row again to collapse the details.

| Series | Coverage | Timing method |
|---|---|---|
| [NPU series](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-history-main) | 29 records, 28 comparisons | Mean time to the first logged validation loss of 3.28 or lower for consecutive available records |
| [NPU tuning](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-history-opt) | 20 comparisons | Full training time for the original and optimized implementations of each record, with equal step counts |
| [H100 series](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#009-history-gpu) | R1–R50, 49 comparisons | Upstream short-track results. R22 uses the remeasured R21 baseline. R50 averages 12 training logs. |
| [R51 local experiments](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#051-history-lab) | Original, P1, P2 and later candidates | Training time over 2,090 steps for full runs. Time per step at three input sizes (S, M, L) for short tests. |

The upstream NPU data comes from 161 logs recorded on eight Ascend 910C devices. Deduplication leaves 151 distinct run summaries. R1 time is estimated from the last 19 steps of each run. R1 and R2 report validation loss only for the main process.

The breakdown separates step count from time per step. Multiply the change in steps by the mean of the two effective step times. Multiply the change in step time by the mean of the two step counts. These two terms add up to the total time difference. Effective step time is mean elapsed time divided by mean step count. It can differ from the logged `step_avg` when the training timer excludes warm-up.

When multiple changes ship together, the measured time difference covers all of them. Separate experiments appear alongside the possible explanations where available. The [R9 incremental tests](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#009-history-gpu) show how more expensive steps can still bring a shorter run below the loss target.

To refresh the embedded results from a local upstream checkout, run `python tools/refresh_records.py ../Project`. The script reads `records/` and the README at the imported commit `2a69b9fa`. It updates only upstream timings. R51 source excerpts and experiment summaries are embedded separately as a snapshot.

## Sources

The viewer uses model definitions, source excerpts and NPU logs for R1–R50 from [SLAI/modded-nanogpt-npu](https://atomgit.com/SLAI/modded-nanogpt-npu), particularly `records/track_1_short_npu`. R51 uses training code and experiment reports from the local `WorkSpaceNPU` project. The original project is [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt). The [MIT license](LICENSE) includes the upstream copyright notice.
