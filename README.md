# A difficulty-matched reference for lost passes on SWE-bench Verified

Across 872 pairs of 2024 submissions that gained at least five percentage points, the median pair lost 13.74% of its earlier passes. Reassigning later passes among issues of similar difficulty gave a median expectation of 13.96%. Among the 872 counts, 786 were inside their central reference range, 65 below and 21 above. A pair falling within the reference can still contain an individual regression.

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
| External pass@1 and conditional repeat loss, Spearman across 21 configurations | −0.936 |

The historical comparison sets aside both submissions and uses the other 49 to stratify each issue by its solve count. It preserves each submission's margins in each band. The repeat reference recovers the fraction of first-run resolutions lost on a second attempt from published five-run pass@1 and pass@2 rates. The experiments use different agents, score ranges and selection rules. Their rates cannot be subtracted to estimate how much of a 2024 loss was caused by switching.

The two hardest bands supplied 4,227 of 17,952 losses (23.55%). An issue had fewer than ten peer passes in these bands. The 25–29 peer-pass band produced the largest count, 2,810.

![Contributions to the total loss count by peer pass count](loss_shares.png)

## Changing the peer group

| Peer pool | Pairs | Peers | Observed (%) | Original (%) | Restricted (%) | Below / inside / above |
|---|---:|---:|---:|---:|---:|---:|
| Different system families | 872 | 43–49 | 13.74 | 13.96 | 14.21 | 69 / 787 / 16 |
| Different named agent organizations | 117 | 11–17 | 13.89 | 14.26 | 17.04 | 29 / 88 / 0 |
| Disjoint named model providers | 126 | 10–29 | 13.74 | 14.66 | 20.14 | 74 / 52 / 0 |
| Peers dated before the earlier record | 287 | 20–46 | 12.74 | 13.65 | 15.63 | 107 / 179 / 1 |

Removing the same system families changed the median expectation only slightly, from 13.96% to 14.21% on all 872 pairs. The model-provider result was different. On its 126 eligible pairs, the observed median was 13.74%. The expectation was 14.66% with all 49 peers, 15.59% using all peers with known providers and 20.14% after excluding providers shared with either endpoint. In that last comparison, 74 of 126 pairs lost fewer passes than the lower bound.

Removing related models also reduces the number of peers. As a check, I drew 32 random peer pools per pair, each the size of its excluded-provider pool, from the peers with known providers. The median of the pairwise mean expected rates was 16.67%. A smaller pool therefore shifted the reference in the same direction, but random thinning did not reproduce the whole shift. Earlier-only peers gave 15.63%, against 14.28% under random thinning of all 49 peers to the same sizes. These comparisons show how the choice of peers changes the difficulty measure. They cannot separate shared training, differences in peer strength and other differences among submissions.

The submitted agent organization and a model’s provider describe different relationships. The directory’s agent project is used as a family label if no organization is listed. The model-provider check uses named model IDs or a reported model display supported by the archive’s corresponding provider tag. Multi-provider records can match either provider. Nineteen records have unknown or ambiguous model provenance. In particular, the archive’s OpenAI tag for the four Lingma records was left unresolved because the model name and accompanying fields do not establish that attribution. Every source metadata Git blob and derived label appears in [peer_metadata.csv](peer_metadata.csv).

All analyses retain the rule of ten difficulty bands as peer pools shrink. Counts use `floor(10 × peer_passes / (number_of_peers + 1))`. For the restricted agent-organization and model-provider analyses, both endpoints need known labels and at least ten unrelated peers. The earlier-only analysis requires twenty strictly earlier peer date prefixes. A prefix orders submissions and does not establish when their scores became available. [Matched peer summaries](peer_summary.csv) · [Per-pair restricted calculations](peer_results.csv)

![Repeat loss against pass@1 across 21 external configurations](repeat_scatter.png)

The three external configurations above 10% loss had the three lowest pass@1 scores in their sweep. Both plotted variables use the same published rates. Only 13 of the historical pairs’ starting scores are in the external score range.

## Reproduce

Run from this directory with Python 3.11 or later. The analysis and checks use the standard library. Inputs are included.

```bash
python run.py
python compare.py
python conditional.py
python peer_metadata.py
python peer_sensitivity.py
python verify.py
python test_compare.py
python test_peer_sensitivity.py
```

The historical reconstruction script reconstructs the paired counts, disclosure bounds and partial-audit results. The second computes the retrospective case-mix controls, repeated-run reference and all 29,997 combinations of an integer gain cutoff and a whole-percent loss allowance. The third script computes each pair’s 2.5th and 97.5th percentiles by convolving exact within-band assignment counts. Tests check bounds by exhaustive enumeration, inspect the paired records, and separately enumerate within-band permutations and count distributions, small hypergeometric samples and ordered repeated trials.

To draw the four figures using the plotting environment tested here:

```bash
python -m pip install matplotlib==3.7.3 "numpy<2"
python make_figure.py
python plot_thresholds.py
python plot_sensitivity.py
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
| [peer_metadata.csv](peer_metadata.csv) | Submission metadata, Git blob identity and the exact system and provider grouping inputs |
| [peer_summary.csv](peer_summary.csv) · [peer_results.csv](peer_results.csv) | Matched reference comparisons for each eligible pair and design |
| [loss_shares.csv](loss_shares.csv) · [repeat_association.csv](repeat_association.csv) | Pooled loss contributions by band and the descriptive association across 21 configurations |
| [loss_shares.png](loss_shares.png) · [repeat_scatter.png](repeat_scatter.png) | Historical loss composition and the separate external repeat-study scatter |
| [thresholds.csv](thresholds.csv) | Eligible pairs, actual exceedances and decisions possible from project totals for every supported pair of thresholds |
| [figure.png](figure.png) · [thresholds.png](thresholds.png) | The Amazon Q conditional reference distribution and threshold sensitivity |

## Inspect a particular switch

To print the 23 public issue IDs and their local audit keys, run `python fetch_data.py --amazon-ids`. This downloads the two pinned source reports, checks their Git blob IDs and matches the extracted task keys to the audit file. Inspect each earlier patch against the issue requirements before calling the later failure a regression. For a deployment decision, choose a second sample reflecting the intended workload and repeat both configurations under matched conditions.

Run `python peer_metadata.py --online` to fetch all 51 pinned metadata files and compare their Git blob IDs, original labels and grouping outcomes with the table.

## Data and attribution

The historical matrix is a derived factual tabulation of public SWE-bench verdicts. The optional `python fetch_data.py` downloads the 51 source reports, verifies their Git blob IDs and compares the reconstructed matrix with the included table. A zero denotes absence from a submission's resolved list and includes cases with no generated output. This archive records one verdict per submission and issue. [Pinned SWE-bench experiments snapshot](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) · [Verified benchmark](https://openai.com/index/introducing-swe-bench-verified/)

The repeat-rate input transcribes the two numeric Verified columns for the 21 main-sweep configurations in Gupta, Chaturvedi, Sengupta, Huan and Deoras, *Dissecting model behavior through agent trajectories*, version 3 (2026), Appendix C, Tables 10–13 and 16. The study reports five attempts per issue. Equation (13) defines its estimator. The inputs retain the published precision. The conditional switch rates and their comparison with the 2024 panel were calculated here. The v3 title page lists Sudipta Sengupta as the third author. Equation (13) appears on printed p. 30 and the five tables on pp. 78–82. The source is licensed under CC BY 4.0. [Source paper](https://arxiv.org/pdf/2606.17454v3) · [Source license](https://creativecommons.org/licenses/by/4.0/)

The published ICML version of SWE-ABS counted 2,184 of 11,041 previously passing patches (19.78%) as failing strengthened tests in its top-30-agent sample. In Section 4.4.1 the authors say they revised or removed overfitted assertions on 53 issues before reporting those results. OpenAI’s benchmark audit examined the complementary problem of correct patches failing flawed tests, as well as evidence of training exposure. These studies clarify what a recorded pass or fail means. Neither supplies a correction factor for the historical submissions. [SWE-ABS](https://proceedings.mlr.press/v306/yu26b.html) · [OpenAI benchmark audit](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)

## Publication and maintenance

Independent preprint maintained by **Vedant Thaker**. The intended outlet is *Information and Software Technology*, Short Communications. The paper examines an empirical software metric and the conditions under which it informs tool selection. The journal lists both empirical software-engineering studies and software quality and metrics in its scope. [Publisher's description of the journal and article type](https://shop.elsevier.com/journals/information-and-software-technology/0950-5849)

[Download the latest preprint](https://github.com/VEDANT1602/coding-agent-retention-audit/releases/latest)
