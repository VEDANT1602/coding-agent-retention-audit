# The issues a higher-scoring coding agent leaves behind

An earlier Amazon Q submission resolved 128 SWE-bench Verified issues. A later one resolved 194. It kept 105 previous successes, gained 89 and lost 23. This study follows those issue-level transitions across 51 archived submissions from 2024 and compares them with two references: equally difficult issues in the same historical panel, and genuine reruns of fixed configurations on the same 500 issues.

[Preprint (PDF)](manuscript.pdf) · [Manuscript](manuscript.md) · [Historical comparisons](results.csv) · [Difficulty-matched results](case_mix.csv)

| Result | Observation |
|---|---:|
| Chronological pairs gaining at least 25 issues | 872 |
| Pairs losing over 10% of earlier resolutions | 622 |
| Median loss among earlier successes | 13.74% |
| Median expected loss after matching peer solve counts | 13.96% |
| Median paired observed minus expected loss | −0.46 percentage points |
| Fixed-configuration repeats, median across 21 configurations | 4.63% |
| Fixed-configuration range | 2.15–15.77% |

The historical comparison sets aside both submissions and uses the other 49 to stratify each issue by its solve count. It preserves each submission's margins in each band. The repeat reference recovers the fraction of first-run resolutions lost on a second attempt from published five-run pass@1 and pass@2 rates. The experiments use different agents, score ranges and selection rules. Their rates cannot be subtracted to estimate how much of a 2024 loss was caused by switching.

![Two curves showing how gain and loss cutoffs affect historical exceedances](thresholds.png)

## Reproduce

Run from this directory with Python 3.11 or later. The analysis and checks use the standard library. Inputs are included.

```bash
python run.py
python compare.py
python verify.py
python test_compare.py
```

The first script reconstructs the paired counts, disclosure bounds and partial-audit results. The second computes the retrospective case-mix controls, repeated-run reference and all 29,997 combinations of an integer gain cutoff and a whole-percent loss allowance. Tests check bounds by exhaustive enumeration, inspect the paired records, and separately enumerate within-band permutations, small hypergeometric samples and ordered repeated trials.

To draw the two figures using the plotting environment tested here:

```bash
python -m pip install matplotlib==3.7.3 "numpy<2"
python make_figure.py
python plot_thresholds.py
```

## Files

| Resource | Unit or purpose |
|---|---|
| [outcomes.csv](outcomes.csv) · [sources.csv](sources.csv) | One issue and its 51 binary verdicts; one source report and Git blob ID per submission |
| [results.csv](results.csv) · [audit.csv](audit.csv) | One positive-gain pair; one primary pair and sample budget |
| [case_mix.csv](case_mix.csv) | One primary pair, its observed losses and five exact permutation means |
| [difficulty_bands.csv](difficulty_bands.csv) | Pair-by-issue counts of earlier successes and actual losses by peer solve-count band |
| [repeat_inputs.csv](repeat_inputs.csv) · [repeats.csv](repeats.csv) | Published pass rates and the derived within-configuration conditional loss rate |
| [thresholds.csv](thresholds.csv) | Eligible pairs, actual exceedances and decisions possible from project totals for every supported pair of thresholds |
| [figure.png](figure.png) · [thresholds.png](thresholds.png) | Amazon Q loss intervals and threshold sensitivity |

## Data and attribution

The historical matrix is a derived factual tabulation of public SWE-bench verdicts. The optional `python fetch_data.py` downloads the 51 source reports, verifies their Git blob IDs and compares the reconstructed matrix with the included table. A zero denotes absence from a submission's resolved list and includes cases with no generated output. This archive records one verdict per submission and issue. [Pinned SWE-bench experiments snapshot](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) · [Verified benchmark](https://openai.com/index/introducing-swe-bench-verified/)

The repeat-rate input transcribes the two numeric Verified columns for the 21 main-sweep configurations in Gupta, Chaturvedi, Sengupta, Huan and Deoras, *Dissecting model behavior through agent trajectories*, version 3 (2026), Appendix C, Tables 10–13 and 16. The study reports five attempts per issue. Equation (13) defines its estimator. The inputs retain the published precision. The conditional switch rates and their comparison with the 2024 panel were calculated here. The source is licensed under CC BY 4.0. [Source paper](https://arxiv.org/pdf/2606.17454v3) · [Source license](https://creativecommons.org/licenses/by/4.0/)

## Publication and maintenance

Independent preprint maintained by **Vedant Thaker**. The intended outlet is *Information and Software Technology*, Short Communications. The paper examines an empirical software metric and the conditions under which it informs tool selection. The journal lists both empirical software-engineering studies and software quality and metrics in its scope. [Publisher's description of the journal and article type](https://shop.elsevier.com/journals/information-and-software-technology/0950-5849)

[Download the latest preprint](https://github.com/VEDANT1602/coding-agent-retention-audit/releases/latest)
