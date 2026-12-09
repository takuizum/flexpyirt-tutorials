# flexpyirt-tutorials

[English](README.md) | 日本語

項目反応理論（IRT）の Python ライブラリ [flexpyirt](https://github.com/takuizum/flexpyirt) の、チュートリアルと
ケーススタディのノートブック。どれも公開データから始めて、手順と結果を 1 つずつ説明する。手元に何もインストールせずに
Google Colab で動く（最初のコードセルが flexpyirt をインストールする）。GitHub 上では、実行しなくても結果が表示される。

各ノートブックの内容と使うデータは、flexpyirt のサイトにまとめてある:
[チュートリアル](https://takuizum.github.io/flexpyirt/ja/tutorials/)、
[ケーススタディ](https://takuizum.github.io/flexpyirt/ja/case-studies/)。

## チュートリアル

分析の目的ごとに分けてある。どのノートブックも単独で動く。

| ノートブック | 開く | 別の言語 |
|---|---|---|
| [0. クイックスタート](notebooks/00_quickstart.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ipynb) |
| [1. テスト開発の事前分析](notebooks/01_test_development.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ipynb) |
| [2. 2 値項目のモデル選択](notebooks/02_dichotomous_models.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ipynb) |
| [3. 多値項目（リッカート型の尺度）のモデル](notebooks/03_polytomous.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ipynb) |
| [4. 得点化と結果の報告](notebooks/04_scoring_and_reporting.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ipynb) |
| [5. 特異項目機能（DIF）の分析](notebooks/05_dif.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ipynb) |
| [6. 調査データの分析（学校の中の生徒、背景変数、推算値）](notebooks/06_survey_data.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ipynb) |
| [7. 尺度のリンキングと等化](notebooks/07_linking_equating.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ipynb) |
| [8. 項目バンクと固定項目パラメータ較正（FIPC）](notebooks/08_item_bank_fipc.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ipynb) |
| [9. 多次元モデルと双因子モデル](notebooks/09_multidimensional.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ipynb) |
| [10. 正規分布でない潜在分布](notebooks/10_nonnormal_latent.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ipynb) |
| [11. 制約、項目の特徴によるモデル（LLTM）、自作の項目モデル](notebooks/11_constraints_lltm_custom.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ipynb) |
| [12. 統計的推測とシミュレーション](notebooks/12_inference_simulation.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ipynb) |
| [13. テストレット（共通の問題文につく項目群）](notebooks/13_testlets.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ipynb) |
| [14. 多肢選択項目の当て推量と事前分布](notebooks/14_priors_guessing.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ipynb) |
| [15. 項目バンクからのテストの組み立てと判定の精度](notebooks/15_test_assembly.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ipynb) |

## ケーススタディ

公開データ 2 つを、回答の読み込みから得点の推定まで分析したもの。

| ノートブック | 開く | 別の言語 |
|---|---|---|
| [LSAT 第 7 セクション（2 値項目、mirt との照合）](notebooks/lsat7.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ipynb) |
| [性格尺度（多値項目、局所依存、DIF）](notebooks/bfi.ja.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ja.ipynb) | [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ipynb) |

## 補足

- ノートブックは PyPI の最新の flexpyirt をインストールし、そのリリースにある機能だけを使う。
- データは実行時にダウンロードする（[Rdatasets](https://vincentarelbundock.github.io/Rdatasets/) と、R パッケージ
  psychTools・sirt の CRAN ミラー）。flexpyirt にもこのリポジトリにも同梱していない。
- Colab の CPU で、それぞれ 1 分から数分で終わる。大半は、初めて推定するときにモデルをコンパイルする時間である。

## ノートブックを変えるとき

ノートブックは `X.ipynb` と `X.ja.ipynb` の組で、コードは同じ（コメントを除く）。出力ごとコミットするので、変えたら
両言語とも実行し直して検査する:

```bash
uv run jupyter nbconvert --to notebook --execute --inplace notebooks/X.ipynb notebooks/X.ja.ipynb
uv run ruff check . && uv run ruff format --check .
uv run pytest -m "not slow"          # 組、Colab のリンク、保存された出力
uv run pytest -m slow -k "runs and X" # 1 つのノートブックのコードを実行する
```

`uv` は Colab と同じく PyPI の最新の flexpyirt を入れる（`uv.lock` はコミットしない）。開発中の flexpyirt で試すとき:

```bash
uv run --with "flexpyirt[plot] @ git+https://github.com/takuizum/flexpyirt@develop" pytest -m slow -k X
```

まだリリースされていない機能を使うノートブックは、flexpyirt のリリースまでブランチに置いておく。

### Colab の実機で確かめる

Colab に入っている Python、pandas、numpy、JAX は手元の環境と違うので、手元で動くノートブックが Colab で動かないことが
ある。ノートブックのコードを変えたときと flexpyirt のリリースの前には、
[Colab CLI](https://pypi.org/project/google-colab-cli/) で Colab そのものの上で実行する:

```bash
uv tool install google-colab-cli
colab sessions                         # 初回は Google アカウントでサインインする
scripts/run_on_colab.sh X              # 1 本だけ。引数なしなら全部
```

スクリプトは CPU の VM を借り、ノートブックごとに新しいカーネルで実行して、最後に VM を返す。まだ PyPI にない flexpyirt で
確かめるときは `FLEXPYIRT` を指定する（スクリプトの冒頭を参照）。

## ライセンス

MIT。データの権利はそれぞれの作者にある（各ノートブックの文献を参照）。
