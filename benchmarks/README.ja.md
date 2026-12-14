# ベンチマークの記録

[English](README.md) | 日本語

flexpyirt のドキュメント（[計算速度](https://takuizum.github.io/flexpyirt/ja/performance/)、
[ほかのライブラリとの比較](https://takuizum.github.io/flexpyirt/ja/comparison/)）に載っている実行時間の元の記録は
[`results/`](results) にある。どのファイルにも、測定したマシン、日付、バージョンを記録してある。測定したときのまま
残してあり、ノートブックを実行し直しても書き換えない。

| `results/` のファイル | 測ったもの | 今、同じものを測るノートブック |
|---|---|---|
| `2026-11-21-apple-m5`、`2026-12-12-apple-m3` | CPU での flexpyirt と R mirt の比較 | [perf_cpu](../notebooks/perf_cpu.ja.ipynb) |
| `2026-11-26-many-groups`、`2026-12-12-apple-m3-many-groups` | CPU での多数の群 | [perf_cpu](../notebooks/perf_cpu.ja.ipynb) |
| `2026-12-12-apple-m3-scaling` | CPU での大きいモデルと多次元のモデル | [perf_gpu](../notebooks/perf_gpu.ja.ipynb) |
| `2026-12-12-apple-m3-batched` | CPU で多数のモデルをまとめて推定する場合（DIF の検定、複数の初期値） | [perf_cpu](../notebooks/perf_cpu.ja.ipynb) |
| `2026-12-12-apple-m3-libraries` | ほかの IRT ライブラリ | [perf_libraries](../notebooks/perf_libraries.ja.ipynb) |
| `2026-12-13-mhrm` | MH-RM と R mirt の比較 | [perf_mhrm](../notebooks/perf_mhrm.ja.ipynb) |
| `colab/2026-12-12-tesla-t4`、`colab/2026-12-12-nvidia-l4`、`colab/2026-12-13-nvidia-a100` | Google Colab の同じ VM の GPU と CPU の比較 | [perf_gpu](../notebooks/perf_gpu.ja.ipynb) |
| `colab/2026-12-12-tpu-v5e-partial` | Google Colab の TPU（途中で打ち切った） | なし |

`.md` は表、`.json` は測定値そのものである。`colab/` のフォルダでは、`compare*.md` が CPU と GPU を比べた表、
`raw-*.json` が測定値、`environment.txt`、`nvidia-smi.txt`、`lscpu.txt`、`free.txt` が VM の情報である。

これらは、flexpyirt のリポジトリにあったスクリプト（`benchmarks/`、最後にあったコミットは `bc3862e`）で測った。
ノートブックはそのスクリプトを置き換えたものである。模擬データと時間の定義は同じだが、数分で終わるように繰り返しの
回数を減らし、一部の条件を省いているので、ノートブックの数値はこれらのファイルの続きではない。
