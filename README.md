# When a higher coding-agent score hides lost resolutions

One public coding-agent submission resolved 66 more benchmark issues than an earlier submission from the same organization. It gained 89 resolutions and lost 23. Every project total stayed level or increased.

![Amazon Q comparison showing the range of possible losses from overall and project totals and the 23 actual losses in the paired results](figure.png)

This short empirical study measures how often a larger score conceals lost coverage, how tightly project totals bound the losses, and how much a reviewer learns by inspecting a random sample of the earlier successes.

[Read the paper (PDF)](manuscript.pdf) · [Download for University of Oklahoma](https://github.com/VEDANT1602/coding-agent-retention-audit/releases/download/working-paper-v1.1/University_of_Oklahoma_Ze_Shi_Li_Coding_Agent_Retention_Vedant_Thaker.pdf) · [Manuscript text](manuscript.md) · [Inspect the comparisons](results.csv) · [Inspect the partial audits](audit.csv)

## Evidence

The study uses all 51 submission directories dated 2024 in a pinned copy of the SWE-bench Verified results archive. It joins their archived resolution flags across the same 500 software issues. Of 1,028 chronological comparisons with a positive score gain, 872 gained at least 25 issues. The headline criterion permits losing at most one tenth of the earlier successes.

| Finding on the 872 qualifying comparisons | Result |
|---|---:|
| Pairs that lost at least one earlier resolution | 853 |
| Pairs that exceeded the 10% loss allowance | 622 |
| Pairs whose threshold status follows from the 12 project totals | 0 |
| Median earlier resolutions lost | 21 |

For each pair, the audit draws at most 64 earlier successes without replacement and checks their later verdicts. Averaging exact sampling probabilities over the cohort gives **55.80% correct decisions, 0.38% wrong decisions and 43.82% inconclusive outcomes**. Publishing the shared-resolution count would instead settle the decision for any specified pair directly.

## Reproduce the results

From the repository root, use Python 3.11 or newer. All analysis and tests use the standard library and run offline.

```bash
python run.py
python verify.py
```

The analysis regenerates [results.csv](results.csv) and [audit.csv](audit.csv). The verifier checks the paired evidence against the raw verdict table, proves the reported bounds by exhaustive enumeration for small populations and cross-checks the sampling calculation against explicit samples. You can also run the verifier first to inspect the distributed results.

To redraw [Figure 1](figure.png) from the single Amazon Q comparison in `results.csv`, run the [chart generator](make_figure.py). The figure was produced with Matplotlib 3.7.3.

```bash
python -m pip install matplotlib==3.7.3 "numpy<2"
python make_figure.py
```

| File | Unit of observation |
|---|---|
| [sources.csv](sources.csv) | One submission, including its source Git blob identifier, resolved count and number of missing generations |
| [outcomes.csv](outcomes.csv) | One task, its project, a stable hashed task key and 51 binary verdicts |
| [results.csv](results.csv) | One chronological comparison with a positive gain, including lost, gained and retained counts and sharp bounds |
| [audit.csv](audit.csv) | One primary comparison and one sampling budget, including probabilities of both decisions and an inconclusive result |
| [fetch_data.py](fetch_data.py) | Optional reconstruction of the verdict matrix from the public source reports |

To check the upstream inputs with an internet connection, run `python fetch_data.py`. The script downloads the 51 pinned JSON reports, verifies each Git blob identifier and compares the reconstructed matrix with the included copy.

## Provenance and interpretation

The source is the public SWE-bench experiments archive at commit `40f164d5b8f1d249bf95a6df8b74b577fd8e519d`. The input tables are a new factual tabulation of reported verdicts. The optional reconstruction downloads status reports only. Source programs, generated patches, issue text and execution logs are outside the artifact. [Upstream reports](https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified) · [Verified benchmark description](https://www.swebench.com/verified.html)

A zero means that this submission did not record the task as resolved. One run can miss a resolution for several reasons. These counts describe the archived runs. They cannot establish the cause of individual changes, correctness of the patches, reliability across repeated runs or productivity in a workplace. The manuscript discusses the relation to research on [paired benchmark verdicts](https://arxiv.org/abs/2609.17394) and [AI tool adoption in software engineering](https://arxiv.org/abs/2406.17325).

Repository maintainer: **Vedant Thaker**.

The intended article type is a Short Communication in *Information and Software Technology*. The empirical question concerns what evidence a team needs when replacing a coding assistant. [Journal scope](https://www.sciencedirect.com/journal/information-and-software-technology/about/aims-and-scope)
