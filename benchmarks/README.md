# Recorded benchmark results

English | [日本語](README.ja.md)

The wall times quoted in flexpyirt's documentation
([Performance](https://takuizum.github.io/flexpyirt/performance/),
[Comparison with other libraries](https://takuizum.github.io/flexpyirt/comparison/)) come from the
files in [`results/`](results). Each file records the machine, the date and the versions it was
measured with. They are kept as measured and are not rewritten when a notebook is run again.

| Files in `results/` | What was measured | Notebook that measures the same now |
|---|---|---|
| `2026-11-21-apple-m5`, `2026-12-12-apple-m3` | flexpyirt against R mirt on a CPU | [perf_cpu](../notebooks/perf_cpu.ipynb) |
| `2026-11-26-many-groups`, `2026-12-12-apple-m3-many-groups` | Many groups on a CPU | [perf_cpu](../notebooks/perf_cpu.ipynb) |
| `2026-12-12-apple-m3-scaling` | Larger and multidimensional models on a CPU | [perf_gpu](../notebooks/perf_gpu.ipynb) |
| `2026-12-12-apple-m3-batched` | Many models at once (DIF refits, several starts) on a CPU | [perf_cpu](../notebooks/perf_cpu.ipynb) |
| `2026-12-12-apple-m3-libraries` | Other IRT libraries | [perf_libraries](../notebooks/perf_libraries.ipynb) |
| `2026-12-13-mhrm` | MH-RM against R mirt | [perf_mhrm](../notebooks/perf_mhrm.ipynb) |
| `colab/2026-12-12-tesla-t4`, `colab/2026-12-12-nvidia-l4`, `colab/2026-12-13-nvidia-a100` | GPU against the CPU of the same Google Colab VM | [perf_gpu](../notebooks/perf_gpu.ipynb) |
| `colab/2026-12-12-tpu-v5e-partial` | A TPU on Google Colab (the run was cut short) | none |

The `.md` files are the tables, the `.json` files the raw measurements. In a `colab/` folder,
`compare*.md` are the CPU-against-GPU tables, `raw-*.json` the raw measurements, and
`environment.txt`, `nvidia-smi.txt`, `lscpu.txt` and `free.txt` describe the VM.

These results were measured with scripts that lived in flexpyirt's repository (`benchmarks/`, last
present at commit `bc3862e`). The notebooks replace those scripts. They use the same simulated
data and the same definitions of the times, but run fewer repetitions and leave out a few
variants so that they finish in minutes, so their numbers are not a continuation of these files.
