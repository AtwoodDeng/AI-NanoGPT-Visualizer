"""Refresh the self-contained viewer from a local NanoGPT NPU checkout."""
import argparse
import json
import re
import statistics
import subprocess
from pathlib import Path

SNAPSHOT = "2a69b9fa658ebb6fac63470c0693d3b14bf94058"
VALIDATION = re.compile(r"step:\s*(\d+)/\d+\s+val_loss:\s*([\d.]+)\s+train_time:\s*([\d.]+)ms\s+step_avg:\s*([\d.]+)ms")


def parse_log(file, baseline):
    text = file.read_text(encoding="utf-8", errors="replace")
    if baseline:
        ms = float(re.search(r"final 19 iters avg: ([\d.]+)ms", text)[1])
        rows = [(int(s), float(loss), int(s) * ms, ms)
                for s, loss in re.findall(r"step (\d+) val_loss ([\d.]+)", text)]
    else:
        rows = [(int(s), float(loss), float(t), float(ms))
                for s, loss, t, ms in VALIDATION.findall(text)]
    if not rows:
        raise ValueError(f"No validation in {file}")
    # R10 seed_000 contains interleaved runs. Use the last validation at each step.
    rows = sorted({r[0]: r for r in rows}.values())
    hits = [r for r in rows if r[1] <= 3.28]
    if not hits:
        raise ValueError(f"No qualifying validation in {file}")
    step, loss, time, ms = rows[-1]
    first = min(hits, key=lambda x: x[0])
    return step, loss, time, ms, first[0], first[2], len(rows)


def npu_data(root):
    out = {}
    for folder in sorted((root / "track_1_short_npu").glob("record_*")):
        key = folder.name[7:10] + ("o" if folder.name.endswith("_optimized") else "")
        if not 1 <= int(key[:3]) <= 50:
            continue
        files = sorted((folder / "logs").glob("*"))
        runs = sorted({parse_log(file, key == "001") for file in files if file.is_file()})
        steps, loss, elapsed, ms, hit_steps, hit_time, _ = map(statistics.mean, zip(*runs))
        out[key] = dict(n=len(runs), steps=steps, loss=round(loss, 7), min=round(elapsed / 60000, 9),
                        ms=round(ms, 5), hitSteps=round(hit_steps, 6), hitMin=round(hit_time / 60000, 9),
                        path=folder.name, checks=[min(r[6] for r in runs), max(r[6] for r in runs)])
    return out


def gpu_data(project, root):
    readme = subprocess.check_output(["git", "-C", str(project), "show", SNAPSHOT + ":README.md"]).decode()
    times = {}
    for line in readme.splitlines():
        row = re.match(r"(\d+) \| ([\d.]+) minutes \|", line)
        if not row or ("records/track_1_short/" not in line and "Introduced the Muon optimizer" not in line):
            continue
        number, minutes = row.groups()
        if int(number) > 49:
            continue
        key = number.zfill(3)
        path = re.search(r"records/track_1_short/([\w-]+)", line)
        if key == "021" and key in times:
            key = "021r"  # latest re-timing for comparison to R22
        times[key] = dict(min=float(minutes), path=path[1] if path else "")
    last = root / "track_1_short" / "2025-12-18_CautiousWDAdam"
    files = sorted(last.glob("*.txt"))
    final = [VALIDATION.findall(file.read_text(encoding="utf-8", errors="replace"))[-1] for file in files]
    assert len(final) == 12 and all(r[0] == "2090" for r in final)
    times["050"] = dict(min=round(statistics.mean(float(r[2]) for r in final) / 60000, 9), path=last.name)
    return times


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("project", type=Path, help="Checkout containing records/ and the upstream Git snapshot")
    project = args.parse_args().project
    root = project / "records"
    npu = npu_data(root)
    gpu = gpu_data(project, root)
    assert len(npu) == 49 and sum(r["n"] for r in npu.values()) == 151
    assert set(gpu) == {f"{n:03}" for n in range(1, 51)} | {"021r"}
    assert all(npu[k[:3]]["steps"] == v["steps"] for k, v in npu.items() if k.endswith("o"))
    page = Path(__file__).resolve().parents[1] / "index.html"
    html = page.read_text(encoding="utf-8")
    for var, obj in (("results", npu), ("gpuRecords", gpu)):
        code = "const " + var + "={\n" + ",\n".join(
            f'  "{key}": ' + json.dumps(value) for key, value in obj.items()) + "\n};"
        html, count = re.subn(r"const " + var + r"=\{.*?\n\};", lambda _: code, html, flags=re.S)
        assert count == 1
    page.write_text(html, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
