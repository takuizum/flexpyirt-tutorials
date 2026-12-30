# flexpyirt-tutorials

English | [日本語](README.ja.md)

Tutorial and case-study notebooks for [flexpyirt](https://github.com/takuizum/flexpyirt), a Python
library for item response theory (IRT). Each notebook starts from public data and explains every
step and every result. They run on Google Colab without installing anything locally: the first
code cell installs flexpyirt. On GitHub the notebooks show their results without running them.

## Tutorials

By kind of analysis. Tutorials 1, 2 and 4 follow one test from the raw answers to the reported
scores, but each notebook runs on its own.

| Tutorial | What it covers | Data | Open |
|---|---|---|---|
| [0. Quickstart](notebooks/00_quickstart.ipynb) | Reading data, fitting a 2PL model, item parameters, item curves and test information, scores, saving the fit | LSAT Section 6: 1000 examinees, 5 items (Bock & Lieberman, 1970) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/00_quickstart.ja.ipynb) |
| [1. Before building a scale](notebooks/01_test_development.ipynb) | Scoring the chosen options with a key, classical item analysis, alpha and omega, option (distractor) analysis, tetrachoric correlations, parallel analysis, the dimensionality report and DETECT | ICAR: 1525 people, 16 multiple-choice items (`iqitems` from psychTools) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/01_test_development.ja.ipynb) |
| [2. Choosing a model for right/wrong items](notebooks/02_dichotomous_models.ipynb) | Rasch, 2PL and 3PL with a prior on guessing; information criteria and the log-likelihood of each examinee; $M_2$; S-X2 and infit / outfit; observed proportions on the item curves; Q3 (with its heat map), LD $X^2$ and the jackknife slope index; how local dependence inflates 3PL slopes | ICAR scored right/wrong (`ability` from psychTools) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/02_dichotomous_models.ja.ipynb) |
| [3. Models for polytomous items](notebooks/03_polytomous.ipynb) | PCM, GPCM, GRM and the nominal response model; nested and non-nested comparisons; reading reversed GPCM thresholds; checking the category order with the nominal model's category scores; category curves, information and reliability; merging sparse categories; S-X2 | Conscientiousness scale of `bfi`: 2800 people, 5 six-point items (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/03_polytomous.ja.ipynb) |
| [4. Scoring and reporting](notebooks/04_scoring_and_reporting.ipynb) | EAP, MAP, ML and WLE with missing answers; plausible values; summed-score conversion tables to a reporting scale; reliability and conditional standard errors; the accuracy and consistency of level decisions; person fit | ICAR scored right/wrong, all 1525 people | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/04_scoring_and_reporting.ja.ipynb) |
| [5. Differential item functioning](notebooks/05_dif.ipynb) | Mantel–Haenszel and logistic regression; multiple-group IRT screening with anchor purification; effect sizes and DTF; item curves by group and the difference of the expected scores along $\theta$; score tests of the anchors; how DIF changes the comparison of group means; a prior on the latent variance of a small group | Verbal aggression: 316 people, 24 items, by gender (`VerbAgg` from lme4) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/05_dif.ja.ipynb) |
| [6. Survey data](notebooks/06_survey_data.ipynb) | Cluster-robust standard errors for students sampled within schools; local dependence within item units; latent regression on background variables; plausible values with and without the background model; regression on plausible values combined with Rubin's rules | PISA 2009 mathematics, Austria: 565 students in 51 schools, 11 items (`data.pisaMath` from sirt) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/06_survey_data.ja.ipynb) |
| [7. Linking and equating](notebooks/07_linking_equating.ipynb) | Linking two separately fitted forms by the Stocking–Lord and Haebara methods; screening common items for drift, with a plot of the common items; robust and precision-weighted linking that let doubtful common items count less; concurrent calibration of two groups; IRT true-score and observed-score equating with standard errors; linking 14 forms at once (equal weights, robust, likelihood-based) and in a chain | TIMSS 2007 mathematics, Russia: 4472 eighth-graders in 14 randomly assigned booklets (`data.timss07.G8.RUS` from sirt) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/07_linking_equating.ja.ipynb) |
| [8. Item banks and FIPC](notebooks/08_item_bank_fipc.ipynb) | Building an item bank and saving it as CSV; fixed item parameter calibration of a new form; comparison with separate calibration and linking; checking the fixed items; a shift of a whole block that item checks miss; adding new items to the bank | TIMSS 2007 mathematics, Russia (as in tutorial 7) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/08_item_bank_fipc.ja.ipynb) |
| [9. Multidimensional and bifactor models](notebooks/09_multidimensional.ipynb) | Local dependence by item type; a confirmatory three-factor model; bifactor models, including one whose specific factor cannot be estimated, seen in the trace of its parameters over the iterations; standardized loadings and explained common variance; standard errors of scores with and without the local dependence; projective IRT; linking and observed-score equating of two multidimensional forms | ICAR, 16 items of four types (as in tutorials 2 and 4) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/09_multidimensional.ja.ipynb) |
| [10. Latent distributions that are not normal](notebooks/10_nonnormal_latent.ipynb) | A scale with a strong floor; empirical histograms, Davidian curves (degree chosen by AIC/BIC) and normal mixtures with several starting values; the estimated latent densities; effects on item parameters and on scores at the ends | Negative-affect words of the Motivational State Questionnaire: 2975 people, 10 items rated 0–3 (`msqR` from psychTools) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/10_nonnormal_latent.ja.ipynb) |
| [11. Constraints, LLTM and user-defined models](notebooks/11_constraints_lltm_custom.ipynb) | Item difficulties from item features (LLTM) and their interactions; a common slope and its equivalence to the Rasch model; constraints written in the parameter table; likelihood-ratio tests of constraints; a normal-ogive item model written in Python | Verbal aggression questionnaire (as in tutorial 5) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/11_constraints_lltm_custom.ja.ipynb) |
| [12. Inference and simulation](notebooks/12_inference_simulation.ipynb) | Oakes, sandwich and cross-product standard errors; Wald tests of linear and nonlinear hypotheses against likelihood-ratio tests; profile-likelihood intervals; parametric and nonparametric bootstrap, and a bootstrap test of $M_2$; a simulation of sample size, failed fits and coverage | LSAT6 (as in tutorial 0) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/12_inference_simulation.ja.ipynb) |
| [13. Testlets](notebooks/13_testlets.ipynb) | Residual correlations within and across item units; a bifactor model whose specific slopes cannot be estimated from three items; a testlet model with equal specific slopes; effects on scores, standard errors and reliability; testlets scored as polytomous items; a simulation of how far a unidimensional model overstates reliability | PISA 2009 reading, Austria: 623 students, 12 items in 4 units (`data.pisaRead` from sirt) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/13_testlets.ja.ipynb) |
| [14. Guessing and priors](notebooks/14_priors_guessing.ipynb) | A mixed-format model (3PL for multiple-choice, 2PL for constructed-response items); boundary estimates of the lower asymptote by maximum likelihood; beta priors by the number of options and their strength; an item whose curve maximum likelihood distorts; standard errors of low scores; a recovery simulation; the 4PL with priors | TIMSS 2007 mathematics, Russia (as in tutorial 7) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/14_priors_guessing.ja.ipynb) |
| [15. Test assembly and classification accuracy](notebooks/15_test_assembly.ipynb) | Item information at a cut score; 20-item tests under content quotas, peaked at the cut, random and maximin; classification accuracy and consistency by Rudner's and Lee's methods checked by simulation; accuracy by test length; parallel tests | Item bank from TIMSS 2007 mathematics, Russia (as in tutorial 7) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/15_test_assembly.ja.ipynb) |
| [16. Testlet copulas](notebooks/16_testlet_copulas.ipynb) | The copula of the items of a testlet given ability, with item parameters that keep their meaning; Frank, Cook–Johnson, Gumbel–Hougaard and boundary-mixture families and how much the data can tell them apart; dependence parameters and Kendall's tau; comparison with the testlet (bifactor) model; effects on scores, reliability and test information; a simulation of how far a model that ignores strong dependence overstates reliability | PISA 2009 reading, Austria: 623 students, 12 items in 4 units (`data.pisaRead` from sirt, as in tutorial 13) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/16_testlet_copulas.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/16_testlet_copulas.ja.ipynb) |
| [17. How many factors? Comparing the methods](notebooks/17_number_of_factors.ipynb) | Parallel analysis with PCA and SMC eigenvalues, Velicer's MAP, the empirical Kaiser criterion, the Hull method with three fit indices, comparison data, and why they disagree (5 to 9 factors); 5- and 6-factor EFA with oblimin rotation read against the intended traits; exploratory DETECT and model-based parallel analysis within each scale (reverse-worded items split off); DIMTEST with a named assessment subtest | `bfi`: 2800 people, 25 six-point personality items (psych); ICAR right/wrong items (psychTools `ability`) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/17_number_of_factors.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/17_number_of_factors.ja.ipynb) |
| [18. Coming from R mirt](notebooks/18_from_mirt.ipynb) | A lookup table from mirt functions to flexpyirt, and each common task side by side: data coding, item types and mixed models, `coef`/`mod2values`/`vcov`, `fscores` (EAP, MAP, ML, WLE, EAPsum, plausible values), `itemfit`, `M2`, `residuals`, `personfit`, `anova`, `multipleGroup` and `DIF`, constraints, fixed and starting values, priors, quadrature, tolerance and SE types, plots; the differences that trip people up | LSAT7 (as in the case study) and the five neuroticism items of `bfi` (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/18_from_mirt.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/18_from_mirt.ja.ipynb) |
| [19. DIF for polytomous items and several groups](notebooks/19_polytomous_dif.ipynb) | Mantel's test and the generalized Mantel–Haenszel test for polytomous items, a two-group GRM screen, what dichotomizing hides, several groups with an omnibus test against pairwise tests and multiplicity, a four-group GRM with effect sizes per focal group, expected-score curves and the group means, what to report | Verbal aggression with its three answer categories (lme4's `VerbAgg`, as in tutorial 5); `bfi` agreeableness, 2709 people in four age bands (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/19_polytomous_dif.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/19_polytomous_dif.ja.ipynb) |
| [20. Figures and tables for an IRT report](notebooks/20_plots_and_tables.ipynb) | Item curves with observed proportions and the table behind them, category curves drawn from a table of probabilities, expected scores and the test characteristic curve, item and test information and the information matrix, Wright maps (2PL and GRM thresholds), sampling ellipses of item parameters, model against observed summed-score distribution, conversion tables, several plots in one figure, saving figures and tables | ICAR (psychTools `ability`) and the `bfi` conscientiousness items (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/20_plots_and_tables.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/20_plots_and_tables.ja.ipynb) |
| [21. Many dimensions: the MH-RM algorithm](notebooks/21_mhrm.ipynb) | Why EM's quadrature grid explodes with the number of factors, EM and MH-RM on the same three-factor model, a confirmatory five-factor GRM through the parameter table, convergence stages and history, Louis standard errors, Monte Carlo error across keys, an exploratory five-factor model with oblimin, EAP scoring on five factors, practical settings | `bfi`: 2800 people, 25 six-point personality items (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/21_mhrm.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/21_mhrm.ja.ipynb) |
| [22. Bayesian estimation by Gibbs sampling](notebooks/22_bayesian_gibbs.ipynb) | The experimental Gibbs samplers of `flexpyirt.experimental`: the logistic (Pólya–Gamma) and probit 2PL with four chains, convergence checks (trace plots, R-hat, bulk and tail ESS, Monte Carlo errors) and an unconverged run for contrast, posterior against MML estimates and standard errors, the factor 1.702, person posteriors and credible intervals, what the priors do with 100 examinees, a probit graded response model | LSAT7 (1000 examinees, 5 items) and the neuroticism items of `bfi` (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/22_bayesian_gibbs.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/22_bayesian_gibbs.ja.ipynb) |
| [23. Factor copula models](notebooks/23_factor_copula.ipynb) | The factor copula model, which ties each item to the trait by a copula (normal, Frank, Gumbel, survival Gumbel), thresholds as margins and δ as dependence, comparing the links and the GRM, Kendall's τ and tail dependence coefficients, pairs of extreme answers as a tail diagnostic, a different link per item, curves, scores and reliability | `bfi` neuroticism: 2800 people, 5 six-point items (psych, the same as the personality case study) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/23_factor_copula.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/23_factor_copula.ja.ipynb) |
| [24. Making fits fast](notebooks/24_speed_tips.ipynb) | Compilation and why the first fit is slow, the compilation cache across sessions (and on Colab via Google Drive), cheap refits of the same shape in a simulation loop, the cost of standard errors and `se=None`, SQUAREM and Anderson acceleration against a looser tolerance, quadrature points, starting values and `n_starts`, when a GPU on Colab helps | simulated data (2PL, graded response, 10-group 2PL) with fixed seeds | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/24_speed_tips.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/24_speed_tips.ja.ipynb) |
| [25. Many factors: QMC, MH-RM and SOMALA compared](notebooks/25_many_factors.ipynb) | A confirmatory five-factor graded model; BA-EM on quasi-Monte Carlo points and how its estimates depend on the number of points; MH-RM and SOMALA, their stages, stopping rules and parameter traces; the three estimators compared in standard errors; an exploratory five-factor model with an oblimin rotation | The 25 personality items of `bfi`: 2800 people, five scales of five six-point items (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/25_many_factors.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/25_many_factors.ja.ipynb) |
| [26. Factor copulas: choosing a link](notebooks/26_factor_copula_links.ipynb) | A copula between each item and the trait (`FactorCopula`); the normal link as the normal-ogive graded model; five links compared; observed and expected pairs of extreme answers; the degrees of freedom of the $t$ link; scores under two links; different links for different items | The five neuroticism items of `bfi`: 2800 people, six-point items (psych) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/26_factor_copula_links.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/26_factor_copula_links.ja.ipynb) |
| [27. Using posterior draws: model comparison, item covariates, consensus calibration (experimental)](notebooks/27_bayesian_model_comparison.ipynb) | The experimental module: sampling the posterior of a 2PL, $\hat R$ and effective sample size; posterior of a function of the parameters; WAIC and PSIS-LOO; a hierarchical item prior with item covariates; consensus calibration of three separately calibrated forms | Verbal aggression: 316 people, 24 items (lme4); three simulated forms of 20 items | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/27_bayesian_model_comparison.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/27_bayesian_model_comparison.ja.ipynb) |

## Case studies

Three public data sets analysed from the raw responses to the scores.

| Case study | What it shows | Data | Open |
|---|---|---|---|
| [LSAT Section 7](notebooks/lsat7.ipynb) | Classical item statistics; Rasch and 2PL models and the likelihood-ratio test between them; the estimates and standard errors next to R mirt's (they agree to better than $10^{-9}$); S-X2 item fit, $M_2$ and local dependence; item curves, test information and a Wright map; summed-score conversion table and EAP scores | 1000 examinees, 5 dichotomous items (Bock & Lieberman, 1970) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/lsat7.ja.ipynb) |
| [A personality scale](notebooks/bfi.ipynb) | Parallel analysis of the 25 items; GRM and GPCM for the five neuroticism items; category curves, information and reliability; item fit and local dependence, and a two-facet model they point to; DIF between men and women with effect sizes; a two-factor model of neuroticism and extraversion; EAP scores | 2800 respondents, 25 six-point personality items (`bfi` from the R package psych), with missing answers | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/bfi.ja.ipynb) |
| [SAT12: a key to check](notebooks/sat12.ipynb) | Checking an answer key against the data; classical item and distractor analysis; dimensionality diagnostics side by side; Rasch, 2PL and 3PL with a prior on guessing, $M_2$; the nominal response model on the chosen options, which finds a second correct answer; item fit and local dependence; the corrected key, reliability, a summed-score table and EAP scores | 600 students, 32 five-option science items with mirt's key (`SAT12` in mirt; Woods et al., 2003) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/sat12.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/sat12.ja.ipynb) |

## Benchmarks

How long flexpyirt takes, measured on the machine the notebook runs on. Each notebook simulates its
data with fixed seeds, times every fit in a new Python process, and shows the times in tables and
a figure. The other programs are optional: a notebook skips the ones that are not installed and
says so.

| Benchmark | What it measures | Besides flexpyirt | Open |
|---|---|---|---|
| [Speed on a CPU, against R mirt](notebooks/perf_cpu.ipynb) | First fit of a process (with compilation) and later fits, plain EM and SQUAREM, with and without standard errors, for six simulated data sets; the same fits in R mirt; many groups; fitting many models at once (DIF tests, several starts) | R with mirt (optional) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_cpu.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_cpu.ja.ipynb) |
| [GPU against the CPU of the same machine](notebooks/perf_gpu.ipynb) | The same fits on both devices and their speed-up; larger and multidimensional models and 10 to 200 groups; the float32 warmup; fitting many models at once | A GPU runtime (without one, only the CPU is timed) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_gpu.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_gpu.ja.ipynb) |
| [Other IRT libraries](notebooks/perf_libraries.ipynb) | Estimation time of the same six data sets in flexpyirt, R mirt, TAM and ltm, and the Python packages mirt and IRTorch, with the log-likelihood each one reached | R with mirt, TAM and ltm; the Python packages `mirt` and `irtorch` (all optional) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_libraries.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_libraries.ja.ipynb) |
| [MH-RM against R mirt](notebooks/perf_mhrm.ipynb) | `fit(method=MHRM())` against mirt's `method = "MHRM"` for three-factor 2PL and graded models of 2,000 to 50,000 respondents and an exploratory six-factor model: time, cycles and log-likelihood | R with mirt (optional) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_mhrm.ipynb) [日本語](https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/perf_mhrm.ja.ipynb) |

- The times stored in the notebooks are one run on one machine (an Apple M3 laptop; the GPU
  notebook was run on a Google Colab T4 runtime). Run a notebook to get the times of your machine.
- The times quoted in flexpyirt's documentation
  ([Performance](https://takuizum.github.io/flexpyirt/performance/),
  [Comparison with other libraries](https://takuizum.github.io/flexpyirt/comparison/)) are kept in
  [`benchmarks/results`](benchmarks/results), with the machine and the versions of each run. They
  were measured with the scripts these notebooks replace.
- To store the outputs of `perf_libraries` with the other Python packages, execute it with
  `uv run --with mirt --with irtorch jupyter nbconvert ...`; they are not dependencies of this
  repository.
- A benchmark notebook takes about 5 to 15 minutes on a CPU, longer with the other programs
  installed, and about 40 minutes on a Colab T4.

## Notes

- The notebooks install the newest flexpyirt on PyPI and use only features of that release.
- The data are downloaded when the notebooks run: LSAT6, `bfi` and `VerbAgg` from
  [Rdatasets](https://vincentarelbundock.github.io/Rdatasets/), the ICAR and `msqR` data from the
  CRAN mirror of the psychTools package (read with [pyreadr](https://pypi.org/project/pyreadr/))
  and the PISA and TIMSS data from the CRAN mirror of the sirt package (read with
  [rdata](https://pypi.org/project/rdata/)); the first cell installs the reader. The LSAT7 data
  are built in the notebook from the published table of response patterns. The data are not
  distributed with flexpyirt or with this repository.
- Most tutorials and case studies take one to five minutes on Colab's CPU, most of it compiling
  the models the first time they are fitted. Tutorials 5, 7, 16, 22 and 26 take 6 to 11 minutes,
  Tutorial 21 (MH-RM) about 13, Tutorial 27 (posterior sampling) about 20 and Tutorial 25
  (five-factor models by three estimators) about 25.
  These are the times of one run with flexpyirt 0.6.0.
- The [user guide](https://takuizum.github.io/flexpyirt/guide/) explains each function in more
  detail.

## Changing a notebook

The notebooks come in pairs, `X.ipynb` and `X.ja.ipynb`, with the same code (comments aside), and
are committed with their outputs. After changing one, run both languages again and check them:

```bash
scripts/execute_notebooks.sh X       # both languages, in place; without a name, every tutorial
uv run ruff check . && uv run ruff format --check .
uv run pytest -m "not slow"          # pairs, Colab links, stored outputs
uv run pytest -m slow -k "runs and X" # runs the code of one notebook
```

`scripts/execute_notebooks.sh` sets `FLEXPYIRT_PROGRESS=0`, so that flexpyirt's progress lines, which
carry times, are not stored with the outputs. It leaves the benchmark notebooks alone unless they
are named.

`uv` installs the newest flexpyirt on PyPI, as Colab does (`uv.lock` is not committed). To try the
notebooks against the development version of flexpyirt:

```bash
uv run --with "flexpyirt[plot] @ git+https://github.com/takuizum/flexpyirt@develop" pytest -m slow -k X
```

A notebook that needs a feature not yet released waits on a branch until the flexpyirt release.

### On a real Colab VM

Colab ships its own Python, pandas, numpy and JAX, and they differ from a local environment, so
a notebook that runs locally can still fail there. Before merging a change to the code of a
notebook, and before a flexpyirt release, run the notebooks on Colab itself with the
[Colab CLI](https://pypi.org/project/google-colab-cli/):

```bash
uv tool install google-colab-cli
colab sessions                         # signs in with a Google account the first time
scripts/run_on_colab.sh X              # one notebook; without arguments, all of them
```

The script rents a CPU VM, runs each notebook in a fresh kernel and releases the VM. To check the
notebooks against a flexpyirt that is not on PyPI yet, set `FLEXPYIRT` (see the script).

## References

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

## License

MIT. The data sets belong to their authors; see the references in each notebook.
