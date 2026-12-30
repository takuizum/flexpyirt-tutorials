# flexpyirt-tutorials

[English](README.md) | 日本語

項目反応理論（IRT）の Python ライブラリ [flexpyirt](https://github.com/takuizum/flexpyirt) の、チュートリアルと
ケーススタディのノートブック。どれも公開データから始めて、手順と結果を 1 つずつ説明する。手元に何もインストールせずに
Google Colab で動く（最初のコードセルが flexpyirt をインストールする）。GitHub 上では、実行しなくても結果が表示される。

## チュートリアル

分析の目的ごとに分けてある。チュートリアル 1、2、4 は 1 つのテストを、生の回答から報告する得点までたどる。ただし、どの
ノートブックも単独で動く。

| チュートリアル | 内容 | データ | 開く |
|---|---|---|---|
| [0. クイックスタート](notebooks/00_quickstart.ja.ipynb) | データの読み込み、2PL モデルの推定、項目パラメータ、項目特性曲線とテスト情報量、得点、推定結果の保存 | LSAT 第 6 セクション: 1000 人、5 項目（Bock & Lieberman, 1970） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ipynb) |
| [1. テスト開発の事前分析](notebooks/01_test_development.ja.ipynb) | 正答キーによる選択肢の採点、古典的項目分析、α と ω、選択肢（誤答選択肢）の分析、テトラコリック相関、平行分析、次元性のレポートと DETECT | ICAR: 1525 人、多肢選択式 16 項目（psychTools の `iqitems`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ipynb) |
| [2. 2 値項目のモデル選択](notebooks/02_dichotomous_models.ja.ipynb) | Rasch、2PL、当て推量に事前分布を置いた 3PL、情報量規準と受検者ごとの対数尤度、$M_2$、S-X2 と infit / outfit、項目特性曲線と観測比率、Q3（ヒートマップも）・LD $X^2$・ジャックナイフ傾き指標、局所依存が 3PL の傾きを大きくすること | 正誤で採点した ICAR（psychTools の `ability`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ipynb) |
| [3. 多値項目のモデル](notebooks/03_polytomous.ja.ipynb) | PCM・GPCM・GRM・名義反応モデル、入れ子のモデルと入れ子でないモデルの比較、GPCM の閾値の逆転の読み方、名義反応モデルのカテゴリ得点によるカテゴリの順序の確認、カテゴリ反応曲線・情報量・信頼性、回答の少ないカテゴリをまとめる影響、S-X2 | `bfi` の誠実性尺度: 2800 人、6 段階の 5 項目（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ipynb) |
| [4. 得点化と結果の報告](notebooks/04_scoring_and_reporting.ja.ipynb) | 欠測のあるデータでの EAP・MAP・ML・WLE、推算値、合計得点から報告用の尺度への換算表、信頼性と条件付き標準誤差、水準判定の正確さと一貫性、受検者適合度 | 正誤で採点した ICAR、1525 人全員 | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ipynb) |
| [5. 特異項目機能（DIF）の分析](notebooks/05_dif.ja.ipynb) | Mantel–Haenszel 法とロジスティック回帰、アンカーを純化する多母集団 IRT のスクリーニング、効果量と DTF、群ごとの項目特性曲線と $\theta$ に沿った期待得点の差、アンカーのスコア検定、DIF が群の平均の比較をどう変えるか、小さい群の潜在分散に置く事前分布 | 言語的攻撃性: 316 人、24 項目、性別で比較（lme4 の `VerbAgg`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ipynb) |
| [6. 調査データの分析](notebooks/06_survey_data.ja.ipynb) | 学校から抽出した生徒のクラスタロバストな標準誤差、大問の中の局所依存、背景変数による潜在回帰、背景変数を条件にした推算値としない推算値、推算値による回帰分析と Rubin の規則による統合 | PISA 2009 の数学（オーストリア）: 51 校の 565 人、11 項目（sirt の `data.pisaMath`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ipynb) |
| [7. リンキングと等化](notebooks/07_linking_equating.ja.ipynb) | 別々に推定した 2 つのフォームの Stocking–Lord 法と Haebara 法によるリンキング、共通項目のドリフトの点検と共通項目の図、疑わしい共通項目の重みを下げるロバストなリンキングと精度で重み付けるリンキング、2 群の同時推定、標準誤差つきの IRT 真値等化と IRT 観測得点等化、14 のフォームの一括リンキング（等しい重み、ロバスト、尤度に基づく方法）と連鎖リンキング | TIMSS 2007 の数学（ロシア）: ランダムに割り当てた 14 冊子に答えた中学 2 年生 4472 人（sirt の `data.timss07.G8.RUS`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ipynb) |
| [8. 項目バンクと FIPC](notebooks/08_item_bank_fipc.ja.ipynb) | 項目バンクの作成と CSV での保存、新しいフォームの固定項目パラメータ較正、単独の推定とリンキングとの比較、固定した項目の点検、項目ごとの点検では見つからないブロック全体のずれ、新しい項目のバンクへの追加 | TIMSS 2007 の数学（ロシア、チュートリアル 7 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ipynb) |
| [9. 多次元モデルと双因子モデル](notebooks/09_multidimensional.ja.ipynb) | 項目の種類ごとの局所依存、確認的な 3 因子モデル、双因子モデル（特殊因子が推定できない例を、反復ごとのパラメータの軌跡で確かめる）、標準化負荷量と説明共通分散、局所依存を考えたときと考えないときの得点の標準誤差、射影 IRT、多次元の 2 つのフォームのリンキングと観測得点等化 | ICAR の 4 種類 16 項目（チュートリアル 2、4 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ipynb) |
| [10. 正規分布でない潜在分布](notebooks/10_nonnormal_latent.ja.ipynb) | 床効果の強い尺度、経験的ヒストグラム、Davidian 曲線（次数を AIC・BIC で選ぶ）、複数の初期値による正規混合分布、推定した潜在分布の密度、項目パラメータと分布の端の得点への影響 | Motivational State Questionnaire の否定的感情の 10 語（0〜3）に答えた 2975 人（psychTools の `msqR`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ipynb) |
| [11. 制約、LLTM、自作のモデル](notebooks/11_constraints_lltm_custom.ja.ipynb) | 項目の特徴とその交互作用で困難度を表す LLTM、共通の傾きと Rasch モデルの同等性、パラメータ表で書く制約、制約の尤度比検定、Python で書いた正規オージャイブモデル | 言語的攻撃性の質問紙（チュートリアル 5 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ipynb) |
| [12. 統計的推測とシミュレーション](notebooks/12_inference_simulation.ja.ipynb) | Oakes・サンドイッチ・外積の標準誤差、線形・非線形の仮説の Wald 検定と尤度比検定、プロファイル尤度の信頼区間、パラメトリック・ノンパラメトリックなブートストラップと $M_2$ のブートストラップ検定、標本の大きさ・推定の失敗・被覆率のシミュレーション | LSAT6（チュートリアル 0 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ipynb) |
| [13. テストレット](notebooks/13_testlets.ja.ipynb) | 大問の中と大問の間の残差相関、3 項目では特殊因子の傾きが推定できない双因子モデル、特殊因子の傾きを等しくしたテストレットモデル、得点・標準誤差・信頼性への影響、テストレットを多値項目として扱う方法、1 次元モデルが信頼性をどれだけ高く見積もるかのシミュレーション | PISA 2009 の読解、オーストリア: 623 人、4 つの大問の 12 項目（sirt の `data.pisaRead`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ipynb) |
| [14. 当て推量と事前分布](notebooks/14_priors_guessing.ja.ipynb) | 混合形式のモデル（多肢選択は 3PL、記述式は 2PL）、最尤推定での下側漸近線の境界解、選択肢の数に応じたベータ事前分布とその強さ、最尤推定で曲線がゆがむ項目、低い得点の標準誤差、回復のシミュレーション、事前分布つきの 4PL | TIMSS 2007 の数学、ロシア（チュートリアル 7 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ipynb) |
| [15. テストの組み立てと判定の精度](notebooks/15_test_assembly.ja.ipynb) | 基準点での項目情報量、内容領域の配分を守った 20 項目のテスト（基準点に集める・無作為・maximin）、Rudner と Lee の方法による判定の精度と一致性とシミュレーションによる確認、テストの長さと精度、並行テスト | TIMSS 2007 の数学、ロシアから作った項目バンク（チュートリアル 7 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ipynb) |
| [16. テストレットのコピュラ](notebooks/16_testlet_copulas.ja.ipynb) | 能力で条件づけたテストレット内の項目のコピュラ（項目パラメータの意味は変わらない）、Frank・Cook–Johnson・Gumbel–Hougaard・境界混合の 4 つの族とデータがそれらを区別できる程度、依存パラメータと Kendall の τ、テストレット（bifactor）モデルとの比較、得点・信頼性・テスト情報量への影響、強い依存を無視したモデルが信頼性をどれだけ高く見積もるかのシミュレーション | PISA 2009 の読解、オーストリア: 623 人、4 つの大問の 12 項目（sirt の `data.pisaRead`、チュートリアル 13 と同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/16_testlet_copulas.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/16_testlet_copulas.ipynb) |
| [17. 因子数の決め方：方法の比較](notebooks/17_number_of_factors.ja.ipynb) | 主成分と SMC の固有値による平行分析、Velicer の MAP、経験的カイザー基準、3 つの適合度指標による Hull 法、比較データ法と、それらが食い違う理由（5〜9 因子）、斜交回転した 5 因子と 6 因子の探索的因子分析と意図した特性との対応、尺度ごとの探索的 DETECT とモデルに基づく平行分析（逆向きの項目が分かれる）、評価用の部分テストを指定した DIMTEST | `bfi`: 2800 人、6 段階の性格項目 25 個（psych）、ICAR の正誤データ（psychTools の `ability`） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/17_number_of_factors.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/17_number_of_factors.ipynb) |
| [18. R の mirt から移る](notebooks/18_from_mirt.ja.ipynb) | mirt の関数から flexpyirt への対応表と、よく使う作業の書き方の対比：データの値の付け方、項目タイプと混合モデル、`coef`・`mod2values`・`vcov`、`fscores`（EAP・MAP・ML・WLE・EAPsum・推算値）、`itemfit`、`M2`、`residuals`、`personfit`、`anova`、`multipleGroup` と `DIF`、制約・固定値・初期値・事前分布、求積点・収束基準・標準誤差の種類、図、つまずきやすい違い | LSAT7（ケーススタディと同じ）と `bfi` の神経症傾向 5 項目（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/18_from_mirt.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/18_from_mirt.ipynb) |
| [19. 多値項目と 3 群以上の DIF](notebooks/19_polytomous_dif.ja.ipynb) | 多値項目の Mantel 検定と一般化 Mantel–Haenszel 検定、2 群の GRM によるスクリーニング、2 値にまとめると見えなくなる DIF、3 群以上での総括的な検定と 2 群ずつの検定と多重性、4 群の GRM と焦点群ごとの効果量・期待得点の曲線・群の平均、報告の書き方 | 言語的攻撃性の 3 段階の回答（lme4 の `VerbAgg`、チュートリアル 5 と同じ）、`bfi` の協調性: 4 つの年齢層の 2709 人（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/19_polytomous_dif.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/19_polytomous_dif.ipynb) |
| [20. IRT の報告に使う図と表](notebooks/20_plots_and_tables.ja.ipynb) | 観測された比率を重ねた項目特性曲線とその元の表、確率の表から描くカテゴリ反応曲線、期待得点とテスト特性曲線、項目情報量・テスト情報量と情報行列、Wright マップ（2PL と GRM の閾値）、項目パラメータの標本誤差の楕円、モデルと観測の合計得点分布の比較、換算表、複数の図を 1 枚にまとめる方法、図と表の保存 | ICAR（psychTools の `ability`）と `bfi` の誠実性の項目（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/20_plots_and_tables.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/20_plots_and_tables.ipynb) |
| [21. 次元の多いモデルと MH-RM 法](notebooks/21_mhrm.ja.ipynb) | 因子が増えると EM の格子点がなぜ手に負えなくなるか、同じ 3 因子モデルでの EM と MH-RM 法の比較、パラメータ表で作る 5 因子の確認的段階反応モデル、ステージと収束の様子、Louis の標準誤差、鍵によるモンテカルロ誤差、oblimin で回転した探索的 5 因子モデル、5 因子での EAP 得点、設定の実際 | `bfi`: 2800 人、6 段階の性格項目 25 個（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/21_mhrm.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/21_mhrm.ipynb) |
| [22. ギブスサンプリングによるベイズ推定](notebooks/22_bayesian_gibbs.ja.ipynb) | `flexpyirt.experimental` の実験的なギブスサンプラー。ロジスティック（Pólya–Gamma）とプロビットの 2PL を 4 本の連鎖で推定、トレースプロット・R-hat・バルクと裾の ESS・モンテカルロ誤差による収束の点検と収束していない連鎖との比較、事後分布と MML の推定値・標準誤差の比較、1.702 という係数、受検者パラメータの事後分布と信用区間、100 人のときの事前分布の影響、プロビットの段階反応モデル | LSAT7（1000 人、5 項目）と `bfi` の神経症傾向の項目（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/22_bayesian_gibbs.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/22_bayesian_gibbs.ipynb) |
| [23. 因子コピュラモデル](notebooks/23_factor_copula.ja.ipynb) | 各項目を特性にコピュラ（正規・Frank・Gumbel・生存 Gumbel）で結ぶ因子コピュラモデル、周辺分布を表す閾値と依存を表す δ、リンクどうしと GRM の比較、Kendall の τ と裾従属係数、極端な回答の組による裾の診断、項目ごとに違うリンク、曲線・得点・信頼性 | `bfi` の神経症傾向: 2800 人、6 段階の 5 項目（psych、性格尺度のケーススタディと同じ） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/23_factor_copula.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/23_factor_copula.ipynb) |
| [24. 推定を速くするには](notebooks/24_speed_tips.ja.ipynb) | 最初の推定が遅い理由（コンパイル）、セッションをまたぐコンパイルのキャッシュ（Colab では Google ドライブに）、シミュレーションのループでの同じ形の推定し直し、標準誤差の費用と `se=None`、SQUAREM と Anderson の加速とゆるい収束基準の比較、求積点の数、初期値と `n_starts`、Colab の GPU が役に立つとき | 乱数のシードを固定して生成したデータ（2PL、段階反応モデル、10 群の 2PL） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/24_speed_tips.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/24_speed_tips.ipynb) |
| [25. 因子が多いモデル: QMC・MH-RM・SOMALA の比較](notebooks/25_many_factors.ja.ipynb) | 確認的な 5 因子の段階反応モデル、準モンテカルロ点での BA-EM と点の数による推定値の違い、MH-RM と SOMALA（段階、停止規則、パラメータの軌跡）、3 つの推定法を標準誤差の単位で比べる、探索的な 5 因子モデルと oblimin 回転 | `bfi` の性格 25 項目: 2800 人、6 段階の 5 項目からなる 5 尺度（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/25_many_factors.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/25_many_factors.ipynb) |
| [26. 因子コピュラ: リンクの選び方](notebooks/26_factor_copula_links.ja.ipynb) | 各項目と特性値を結ぶコピュラ（`FactorCopula`）、正規リンクと正規累積型の段階反応モデル、5 つのリンクの比較、両端の回答の組の観測値と期待値、$t$ リンクの自由度、2 つのリンクでの得点、項目ごとに違うリンク | `bfi` の神経症傾向 5 項目: 2800 人、6 段階（psych） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/26_factor_copula_links.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/26_factor_copula_links.ipynb) |
| [27. 事後標本の使い方: モデル比較、項目の共変量、合意較正（実験的機能）](notebooks/27_bayesian_model_comparison.ja.ipynb) | 実験的モジュール: 2PL の事後分布からの抽出、$\hat R$ と有効標本サイズ、パラメータの関数の事後分布、WAIC と PSIS-LOO、項目の共変量をもつ階層的な事前分布、別々に較正した 3 つのフォームの合意較正 | 言語攻撃性: 316 人、24 項目（lme4）、シミュレーションした 20 項目のフォーム 3 つ | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/27_bayesian_model_comparison.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/27_bayesian_model_comparison.ipynb) |

## ケーススタディ

公開データ 3 つを、回答の読み込みから得点の推定まで分析したもの。

| ケーススタディ | 内容 | データ | 開く |
|---|---|---|---|
| [LSAT 第 7 セクション](notebooks/lsat7.ja.ipynb) | 古典的な項目統計、Rasch モデルと 2PL モデルとその尤度比検定、推定値と標準誤差を R の mirt と並べた比較（$10^{-9}$ より小さい差で一致）、S-X2 による項目適合度、$M_2$、局所依存、項目特性曲線・テスト情報量・Wright マップ、合計得点の換算表と EAP 得点 | 1000 人、2 値項目 5 つ（Bock & Lieberman, 1970） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ipynb) |
| [性格尺度](notebooks/bfi.ja.ipynb) | 25 項目の平行分析、神経症傾向 5 項目への GRM と GPCM、カテゴリ特性曲線・情報量・信頼性、項目適合度と局所依存およびそこから導かれる 2 側面のモデル、男女間の DIF と効果量、神経症傾向と外向性の 2 因子モデル、EAP 得点 | 2800 人、6 件法の性格項目 25 個（R の psych パッケージの `bfi`）、欠測あり | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ipynb) |
| [SAT12: 正答キーの点検](notebooks/sat12.ja.ipynb) | 正答キーをデータで確かめる方法、古典的な項目分析と選択肢の分析、次元性の診断の比較、Rasch・2PL・当て推量に事前分布を置いた 3PL と $M_2$、選ばれた選択肢への名義反応モデルによる 2 つ目の正答の発見、項目適合度と局所依存、キーを直した後の信頼性・合計得点の換算表・EAP 得点 | 600 人、5 択の理科 32 項目と mirt の正答キー（mirt の `SAT12`、Woods et al., 2003） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/sat12.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/sat12.ipynb) |

## ベンチマーク

flexpyirt の推定にかかる時間を、ノートブックを実行したマシンで測る。どのノートブックも、シードを固定してデータを
生成し、推定ごとに新しい Python のプロセスで時間を測り、結果を表と図にまとめる。ほかのプログラムは任意で、入って
いないものは省き、省いたことを表示する。

| ベンチマーク | 測るもの | flexpyirt のほかに使うもの | 開く |
|---|---|---|---|
| [CPU での速さと R mirt との比較](notebooks/perf_cpu.ja.ipynb) | 6 つの模擬データについて、プロセスで最初の推定（コンパイルを含む）と 2 回目以降の推定、EM と SQUAREM、標準誤差の有無。同じ推定を R の mirt で行った時間。多数の群。多数のモデルをまとめて推定する場合（DIF の検定、複数の初期値） | R と mirt（任意） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_cpu.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_cpu.ipynb) |
| [GPU と同じマシンの CPU の比較](notebooks/perf_gpu.ja.ipynb) | 同じ推定を両方のデバイスで行った時間と速度比。大きいモデル、多次元のモデル、10〜200 群。float32 のウォームアップ。多数のモデルをまとめて推定する場合 | GPU のランタイム（なければ CPU だけを測る） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_gpu.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_gpu.ipynb) |
| [ほかの IRT ライブラリとの比較](notebooks/perf_libraries.ja.ipynb) | 同じ 6 つのデータを flexpyirt、R の mirt・TAM・ltm、Python の mirt・IRTorch で推定した時間と、それぞれが達した対数尤度 | R と mirt・TAM・ltm、Python の `mirt` と `irtorch`（どれも任意） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_libraries.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_libraries.ipynb) |
| [MH-RM と R mirt の比較](notebooks/perf_mhrm.ja.ipynb) | `fit(method=MHRM())` と mirt の `method = "MHRM"`。2,000〜50,000 人の 3 因子の 2PL と段階反応モデル、探索的な 6 因子モデルについて、時間、サイクル数、対数尤度 | R と mirt（任意） | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_mhrm.ja.ipynb) [English](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_mhrm.ipynb) |

- ノートブックに保存されている時間は、1 台のマシン（Apple M3 のノート PC）での 1 回の実行結果である。GPU の
  ノートブックは Google Colab の T4 のランタイムで実行した。自分のマシンの時間は、ノートブックを実行して測る。
- flexpyirt のドキュメント（[計算速度](https://takuizum.github.io/flexpyirt/ja/performance/)、
  [ほかのライブラリとの比較](https://takuizum.github.io/flexpyirt/ja/comparison/)）に載っている時間の元の記録は
  [`benchmarks/results`](benchmarks/results) にあり、測定したマシンとバージョンも記録してある。これらは、この
  ノートブックに置き換える前のスクリプトで測った。
- `perf_libraries` の出力をほかの Python パッケージ込みで保存するときは、
  `uv run --with mirt --with irtorch jupyter nbconvert ...` で実行する。この 2 つはこのリポジトリの依存には入れて
  いない。
- ベンチマークのノートブックは CPU で 5〜15 分ほどかかる。ほかのプログラムが入っていればその分長くなる。Colab の
  T4 では 40 分ほどかかる。

## 補足

- ノートブックは PyPI の最新の flexpyirt をインストールし、そのリリースにある機能だけを使う。
- データはノートブックの実行時にダウンロードする。LSAT6、`bfi`、`VerbAgg` は
  [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/) から、ICAR と `msqR` のデータは psychTools パッケージの
  CRAN のミラーから（[pyreadr](https://pypi.org/project/pyreadr/) で読む）、PISA と TIMSS のデータは sirt パッケージの
  CRAN のミラーから（[rdata](https://pypi.org/project/rdata/) で読む）取得する。読むためのパッケージは最初のセルが
  インストールする。LSAT7 のデータは、公表されている解答パターンの表からノートブックの中で作る。データは flexpyirt にも
  このリポジトリにも同梱していない。
- チュートリアルとケーススタディの多くは、Colab の CPU で 1〜5 分で終わる。大半は、初めて推定するときにモデルをコンパイルする時間である。チュートリアル 5、7、16、22、26 は 6〜11 分、MH-RM 法のチュートリアル 21 は 13 分ほど、事後分布から標本を抽出するチュートリアル 27 は 20 分ほど、5 因子モデルを 3 つの方法で推定するチュートリアル 25 は 25 分ほどかかる。いずれも flexpyirt 0.6.0 で 1 回実行したときの時間である。
- 関数ごとの詳しい説明は[ユーザーガイド](https://takuizum.github.io/flexpyirt/ja/guide/)にある。

## ノートブックを変えるとき

ノートブックは `X.ipynb` と `X.ja.ipynb` の組で、コードは同じ（コメントを除く）。出力ごとコミットするので、変えたら
両言語とも実行し直して検査する:

```bash
scripts/execute_notebooks.sh X       # 両言語をその場で実行する。名前を省くとチュートリアル全部
uv run ruff check . && uv run ruff format --check .
uv run pytest -m "not slow"          # 組、Colab のリンク、保存された出力
uv run pytest -m slow -k "runs and X" # 1 つのノートブックのコードを実行する
```

`scripts/execute_notebooks.sh` は `FLEXPYIRT_PROGRESS=0` を指定して実行する。flexpyirt の進捗表示には所要時間が入るので、
出力と一緒に保存しないためである。ベンチマークのノートブックは、名前を指定しないかぎり実行しない。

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

## 文献

- Bock, R. D., & Lieberman, M. (1970). Fitting a response model for *n* dichotomously scored
  items. *Psychometrika*, 35(2), 179–197.
- Bradlow, E. T., Wainer, H., & Wang, X. (1999). A Bayesian random effects model for testlets. *Psychometrika*,
  64(2), 153–168.
- Condon, D. M., & Revelle, W. (2014). The International Cognitive Ability Resource: Development and
  initial validation of a public-domain measure. *Intelligence*, 43, 52–64.
- De Boeck, P., & Wilson, M. (Eds.). (2004). *Explanatory item response models: A generalized linear
  and nonlinear approach*. Springer.
- Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
- Fischer, G. H. (1973). The linear logistic test model as an instrument in educational research. *Acta
  Psychologica*, 37(6), 359–374.
- Gibbons, R. D., & Hedeker, D. R. (1992). Full-information item bi-factor analysis. *Psychometrika*, 57(3),
  423–436.
- Goldberg, L. R. (1999). A broad-bandwidth, public domain, personality inventory measuring the
  lower-level facets of several five-factor models. In I. Mervielde, I. Deary, F. De Fruyt, &
  F. Ostendorf (Eds.), *Personality psychology in Europe* (Vol. 7, pp. 7–28). Tilburg University Press.
- Ip, E. H. (2010). Empirically indistinguishable multidimensional IRT and locally dependent unidimensional item
  response models. *British Journal of Mathematical and Statistical Psychology*, 63(2), 395–416.
- Kim, S. (2006). A comparative study of IRT fixed parameter calibration methods. *Journal of Educational
  Measurement*, 43(4), 355–381.
- Kolen, M. J., & Brennan, R. L. (2014). *Test equating, scaling, and linking* (3rd ed.). Springer.
- Lord, F. M. (1952). *A theory of test scores* (Psychometric Monograph No. 7). Psychometric Society.
- Mislevy, R. J. (1984). Estimating latent distributions. *Psychometrika*, 49(3), 359–381.
- Mislevy, R. J. (1986). Bayes modal estimation in item response models. *Psychometrika*, 51(2), 177–195.
- OECD. (2012). *PISA 2009 technical report*. OECD Publishing.
- Reise, S. P. (2012). The rediscovery of bifactor measurement models. *Multivariate Behavioral Research*, 47(5),
  667–696.
- Revelle, W. (2024). *psych: Procedures for psychological, psychometric, and personality research*
  [R package]. <https://CRAN.R-project.org/package=psych>
- Revelle, W. (2024). *psychTools: Tools to accompany the 'psych' package for psychological research*
  [R package]. <https://CRAN.R-project.org/package=psychTools>
- Revelle, W., & Anderson, K. J. (1998). *Personality, motivation and cognitive performance* (Final report to the
  Army Research Institute on contract MDA 903-93-K-0008). Northwestern University.
- Robitzsch, A. (2024). *sirt: Supplementary item response theory models* [R package].
  <https://CRAN.R-project.org/package=sirt>
- van der Linden, W. J. (2005). *Linear models for optimal test design*. Springer.
- Watson, D., Clark, L. A., & Tellegen, A. (1988). Development and validation of brief measures of positive and
  negative affect: The PANAS scales. *Journal of Personality and Social Psychology*, 54(6), 1063–1070.
- Woods, C. M. (2007). Empirical histograms in item response theory with ordinal data. *Educational and
  Psychological Measurement*, 67(1), 73–87.
- Woods, C. M., & Lin, N. (2009). Item response theory with estimation of the latent density using Davidian curves.
  *Applied Psychological Measurement*, 33(2), 102–117.

## ライセンス

MIT。データの権利はそれぞれの作者にある（各ノートブックの文献を参照）。
