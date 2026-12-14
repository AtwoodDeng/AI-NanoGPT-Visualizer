# NanoGPT 3D Visualizer

[简体中文](README.md) · **English**

Explore 10 NanoGPT architectures and implementations from Records 1–50. Rotate the network, step through a Transformer block, or compare nine sets of changes against their training logs.

## Open the viewer

**[Open in English](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en)** · [打开中文版](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=cn) · [Change history](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#002-history-main) · [R17 walkthrough](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-1)

Choose **EN / CN** in the top right to switch languages without losing the camera angle or current selection. The browser remembers your choice. A link with `?lang=en` or `?lang=cn` opens in that language. With no language in the link and no saved preference, the viewer opens in Chinese. Python excerpts retain their original text.

To work offline, [download the ZIP](https://github.com/AtwoodDeng/AI-NanoGPT-Visualizer/archive/refs/heads/main.zip), extract it and open `index.html` in a browser. The viewer needs no Python installation, model weights or web server.

## Explore the model

1. Select R1 in **Overview**. Drag to rotate, scroll to zoom and click a module to see tensor shapes and parameter counts. Press Space to play the forward pass.
2. Double-click a Transformer block to open **Block**. Use the left and right arrow keys to follow the computation. Choose **Source** to see the corresponding Python code.
3. Open **Changes** for R17 to explore skip connections, [value embeddings](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-change-2) and sliding attention windows. Select the R17 variant marked with a lightning bolt to inspect its NPU optimizations.

## Read the timing data

In **History**, select a row to inspect the before and after times, the difference, possible reasons and source logs. Sort by record, seconds saved, percentage reduction or seconds added. Navigate with the arrow keys. On phones, tap the selected row again to collapse the details.

| Series | Coverage | Timing method |
|---|---|---|
| [NPU series](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-history-main) | 29 records, 28 comparisons | Mean time to the first logged validation loss of 3.28 or lower for consecutive available records |
| [NPU tuning](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#017-history-opt) | 20 comparisons | Full training time for the original and optimized implementations of each record, with equal step counts |
| [H100 series](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#009-history-gpu) | R1–R50, 49 comparisons | Upstream short-track results. R22 uses the remeasured R21 baseline. R50 averages 12 training logs. |

The NPU data comes from 161 logs recorded on eight Ascend 910C devices. Deduplication leaves 151 distinct run summaries. R1 time is estimated from the last 19 steps of each run. R1 and R2 report validation loss only for the main process.

The breakdown separates step count from time per step. Multiply the change in steps by the mean of the two effective step times. Multiply the change in step time by the mean of the two step counts. These two terms add up to the total time difference. Effective step time is mean elapsed time divided by mean step count. It can differ from the logged `step_avg` when the training timer excludes warm-up.

When multiple changes ship together, the measured time difference covers all of them. Separate experiments appear alongside the possible explanations where available. The [R9 incremental tests](https://atwooddeng.github.io/AI-NanoGPT-Visualizer/?lang=en#009-history-gpu) show how more expensive steps can still bring a shorter run below the loss target.

To refresh the embedded results from a local upstream checkout, run `python tools/refresh_records.py ../Project`. The script reads `records/` and the README at the imported commit `2a69b9fa`. It only updates timing data in the HTML file.

## Sources

The viewer uses model definitions, source excerpts and logs from [SLAI/modded-nanogpt-npu](https://atomgit.com/SLAI/modded-nanogpt-npu), particularly `records/track_1_short_npu`. The original project is [KellerJordan/modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt). The [MIT license](LICENSE) includes the upstream copyright notice.
