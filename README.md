# A difficulty-matched reference for lost passes on SWE-bench Verified

Across 872 pairs of 2024 submissions that gained at least five percentage points, the median pair lost 13.74% of its earlier passes. Reassigning later passes among issues of similar difficulty gave a median expectation of 13.96%. Which issues disappeared is observable. Whether an agent repeatedly fails on them requires further runs.

The May and July Amazon Q submissions illustrate the difference. July gained 66 passes overall and lost 23 of May’s 128. Under the within-band reference the expectation was 32.28 losses and the central 95% of counts lay between 27 and 38. The archive identifies 23 cases to inspect. This pair actually retained more May passes than the reference typically produces.

[Preprint (PDF)](manuscript.pdf) · [Manuscript](manuscript.md) · [Historical comparisons](results.csv) · [Difficulty-matched results](case_mix.csv)

| Result | Observation |
|---|---:|
| Chronological pairs gaining at least 25 issues | 872 |
| Pairs losing over 10% of earlier resolutions | 622 |
| Median loss among earlier successes | 13.74% |
| Median expected loss after matching peer solve counts | 13.96% |
| Median paired observed minus expected loss | −0.46 percentage points |
| Pairs below / inside / above their central reference range | 65 / 786 / 21 |
| Fixed-configuration repeats, median across 21 configurations | 4.63% |
| Fixed-configuration range | 2.15–15.77% |

The historical comparison sets aside both submissions and uses the other 49 to stratify each issue by its solve count. It preserves each submission's margins in each band. The repeat reference recovers the fraction of first-run resolutions lost on a second attempt from published five-run pass@1 and pass@2 rates. The experiments use different agents, score ranges and selection rules. Their rates cannot be subtracted to estimate how much of a 2024 loss was caused by switching.

![Two curves showing how gain and loss cutoffs affect historical exceedances](thresholds.png)

## Reproduce

Run from this directory with Python 3.11 or later. The analysis and checks use the standard library. Inputs are included.

```bash
python run.py
python compare.py
python conditional.py
python verify.py
python test_compare.py
```

The first script reconstructs the paired counts, disclosure bounds and partial-audit results. The second computes the retrospective case-mix controls, repeated-run reference and all 29,997 combinations of an integer gain cutoff and a whole-percent loss allowance. The third script computes each pair’s 2.5th and 97.5th percentiles by convolving exact within-band assignment counts. Tests check bounds by exhaustive enumeration, inspect the paired records, and separately enumerate within-band permutations and count distributions, small hypergeometric samples and ordered repeated trials.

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
| [conditional_ranges.csv](conditional_ranges.csv) | Observed count, expected count and exact central range for each of the 872 pairs |
| [amazon_audit.csv](amazon_audit.csv) · [amazon_reference.csv](amazon_reference.csv) | The 23 May-to-July losses and their peer pass counts, plus the illustrated pair’s reference distribution |
| [difficulty_bands.csv](difficulty_bands.csv) | Pair-by-issue counts of earlier successes and actual losses by peer solve-count band |
| [repeat_inputs.csv](repeat_inputs.csv) · [repeats.csv](repeats.csv) | Published pass rates and the derived within-configuration conditional loss rate |
| [thresholds.csv](thresholds.csv) | Eligible pairs, actual exceedances and decisions possible from project totals for every supported pair of thresholds |
| [figure.png](figure.png) · [thresholds.png](thresholds.png) | The Amazon Q conditional reference distribution and threshold sensitivity |

## Inspect a particular switch

To print the 23 public issue IDs and their local audit keys, run `python fetch_data.py --amazon-ids`. This downloads the two pinned source reports, checks their Git blob IDs and matches the extracted task keys to the audit file. Inspect each earlier patch against the issue requirements before calling the later failure a regression. For a deployment decision, choose a second sample reflecting the intended workload and repeat both configurations under matched conditions.

## Data and attribution

The historical matrix is a derived factual tabulation of public SWE-bench verdicts. The optional `python fetch_data.py` downloads the 51 source reports, verifies their Git blob IDs and compares the reconstructed matrix with the included table. A zero denotes absence from a submission's resolved list and includes cases with no generated output. This archive records one verdict per submission and issue. [Pinned SWE-bench experiments snapshot](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) · [Verified benchmark](https://openai.com/index/introducing-swe-bench-verified/)

The repeat-rate input transcribes the two numeric Verified columns for the 21 main-sweep configurations in Gupta, Chaturvedi, Sengupta, Huan and Deoras, *Dissecting model behavior through agent trajectories*, version 3 (2026), Appendix C, Tables 10–13 and 16. The study reports five attempts per issue. Equation (13) defines its estimator. The inputs retain the published precision. The conditional switch rates and their comparison with the 2024 panel were calculated here. The v3 title page lists Sudipta Sengupta as the third author. Equation (13) appears on printed p. 30 and the five tables on pp. 78–82. The source is licensed under CC BY 4.0. [Source paper](https://arxiv.org/pdf/2606.17454v3) · [Source license](https://creativecommons.org/licenses/by/4.0/)

The SWE-ABS authors counted 2,184 of 11,041 previously passing patches as failing strengthened tests in their top-30-agent sample. OpenAI’s benchmark audit examined the complementary problem of correct patches failing flawed tests, as well as evidence of training exposure. These studies clarify what a recorded pass or fail means. Neither supplies a correction factor for the historical submissions. [SWE-ABS](https://arxiv.org/pdf/2603.00520v1) · [OpenAI benchmark audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)

## Publication and maintenance

Independent preprint maintained by **Vedant Thaker**. The intended outlet is *Information and Software Technology*, Short Communications. The paper examines an empirical software metric and the conditions under which it informs tool selection. The journal lists both empirical software-engineering studies and software quality and metrics in its scope. [Publisher's description of the journal and article type](https://shop.elsevier.com/journals/information-and-software-technology/0950-5849)

[Download the latest preprint](https://github.com/VEDANT1602/coding-agent-retention-audit/releases/latest)
