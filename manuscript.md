# When a higher coding-agent score hides lost resolutions

**Vedant Thaker**  
Working paper · 30 November 2026

## Abstract

How much of a coding assistant's earlier coverage survives a gain on the leaderboard? We tested whether scores for individual software projects could answer that question. We paired verdicts from 51 submissions dated 2024 on the same 500 SWE-bench Verified issues. In 872 chronological comparisons, the later submission resolved at least 25 more issues overall. In 622 of these comparisons, it lost more than one in ten of the earlier submission's successes. Even with separate resolution counts for all 12 projects, each of the 872 comparisons was consistent with both acceptable and excessive loss. We also evaluated an audit that checks the later verdict on a random sample of up to 64 earlier successes. Its exact finite-population probabilities, averaged across comparisons, were 55.80% for a correct decision, 0.38% for a wrong decision and 43.82% for an inconclusive result. For a named pair, publishing one additional count would settle the retention question on this benchmark. That count is the number of issues both submissions recorded as resolved.

## The decision behind a score gain

The earlier of two Amazon Q submissions in the SWE-bench archive resolved 128 issues. The later one resolved 194. The totals give a reviewer the net gain. Matching the issues shows where that gain came from. The later run gained 89 resolutions and lost 23, even though every project's total held steady or rose. The overall gain of 13.2 percentage points can conceal a loss that matters to a practitioner whose work resembles one of those cases.

Organizations choosing a coding assistant need evidence they can explain to the people who will use it. Li and colleagues examined AI adoption through practitioner interviews and a survey [1]. Wu and colleagues studied developers' intentions, actions, tools and emotions during AI-assisted programming [2]. We examine one piece of evidence available to those making a choice. Pairing benchmark outcomes shows which earlier successes a selected run preserved. The benchmark alone cannot tell a practitioner which of those losses matter for their work.

SWE-bench uses repository tests to evaluate whether a submission resolves a software issue [3]. The Verified split contains 500 human-filtered instances [4]. Liu and colleagues used paired verdicts to study whether one set of successes contains another, to compare scaffolds and to assess whether nearby leaderboard entries can be ordered [5]. We ask what a reviewer can establish once a later system has posted a substantial score gain. Do losses among earlier successes stay within a specified allowance? We assess successively more detailed reports against the full paired record and distinguish evidence of excessive loss from insufficient evidence for either decision.

## Data and comparison population

We took all 51 Verified submission directories with a 2024 date prefix from the official SWE-bench experiments repository at commit 40f164d5b8f1d249bf95a6df8b74b577fd8e519d [6]. For each directory, we extracted the issue identifiers in its archived resolved list. Five reports enumerate the full test set when their generated and no-generation records are combined. All five give the same set, and it includes every resolution reported by the 51 submissions. Our matrix contains 25,500 binary outcomes on 500 issues from 12 projects. Django contributes 231 issues and SymPy 75. Together the other ten projects contribute 194.

A one records an issue on the submission's resolved list. Every other issue receives a zero, including any for which the submission generated no output. Some submissions share developers, models or tools. We use archive dates to order a hypothetical switch. A later date does not establish that one tool replaced the other in production. The runs in this period resolved between 14 and 311 issues. The bounded window keeps the evidence available for inspection and limits our performance claims to these archived submissions.

We found 1,028 comparisons in which one submission had both a strictly later archive date and a higher score. For the main analysis, we required a gain of at least 25 out of 500 issues, or five percentage points. That left 872 comparisons. We also set a criterion for an acceptable switch. The later submission had to retain at least 90% of the earlier successes. We chose both thresholds for this analysis. Every eligible pair has equal weight. Because pairs can share a submission, we make no assumption of independence across them and use no pair-level significance test.

## What is identifiable from totals?

Consider two submissions evaluated on the same N issues. The earlier one resolved A and the later one resolved B. Of these, L were resolved only by the earlier run and G only by the later run. The observed score gap is G - L. Many different combinations of gains and losses can produce the same gap.

The smallest possible value of L is max(0, A - B). To attain it, place every success of the run with fewer resolutions among the successes of the other run. The largest possible L is min(A, N - B). To attain it, place as many earlier successes as possible among the later failures. When both runs give totals by project, calculate these bounds for each project and sum the lower and upper bounds separately. Each issue belongs to exactly one project, so the placements giving these bounds can hold at the same time in every project. These bounds are sharp for the finite benchmark. They require no assumption of random sampling or independent solver errors.

We allow up to K = floor(A / 10) losses. If the upper bound is at or below K, the pair meets the retention criterion. If the lower bound exceeds K, losses exceed the allowance. Any interval spanning the two possibilities leaves the decision open. Complete paired outcomes give L directly. A publisher could provide the same answer by reporting how many issues both submissions resolved. Subtract that number from A to obtain L. Earlier work [5] motivates reporting paired outcomes. Here we measure how far a reviewer can get on this directional decision with project totals alone.

## An audit when only some outcomes can be joined

A reviewer who has the list of earlier successes can draw m of them uniformly without replacement and retrieve the later verdict for each. The audit needs both that list and access to the later verdicts for the sampled issues. Project totals supply neither. We allow 16, 32 or 64 checks. If the earlier run solved fewer issues than the budget permits, the reviewer checks them all. One check means retrieving one paired verdict. We assign no runtime, token cost or human-review charge to a check.

Suppose L of the A earlier successes were lost. In a sample of m, the number of losses X follows a hypergeometric distribution. Few observed losses favor retention. We declare retention if, at L = K + 1, the probability of observing X or fewer losses is at most 0.05. To declare excessive loss, we require that at L = K the probability of observing X or more losses is at most 0.05. In all other cases the audit is inconclusive. These boundary values of L give the largest probability of a wrong declaration on their respective sides. Each directional error bound applies to a single comparison. It offers no simultaneous guarantee across the 872 decisions.

The full record gives us L for each pair. For each possible number of sampled losses, we calculate its exact probability at that L and add it to the total for the corresponding audit decision. Table 2 averages the resulting probabilities across pairs. This computation uses the recorded outcomes directly and requires no artificial outcomes, repeat agent runs or Monte Carlo draws.

## How much earlier coverage disappears?

Table 1 compares the losses in the paired record with the losses a reviewer could prove from project totals. Each row includes every chronological comparison with at least the indicated net gain. Widths are in issues. We calculate the median width separately for the overall and project totals.

| Minimum net gain | Pairs | Median earlier successes lost | Actually above 10% loss | Proven above 10% by project totals | Median width, global / project |
|---|---:|---:|---:|---:|---:|
| 1 issue | 1,028 | 23 | 777 | 6 | 144 / 137 |
| 25 issues | 872 | 21 | 622 | 0 | 135 / 129 |
| 50 issues | 691 | 16 | 449 | 0 | 129 / 124 |

Of the 872 primary comparisons, 853 lost at least one earlier success. We calculated the fraction of earlier successes lost in each pair. Its median was 13.74%. Project totals alone established that at least one loss occurred in 358 pairs. In the other 514, every project's total stayed level or increased. Across pairs, the median reduction in interval width from using project totals was six issues. Even so, every interval included losses both within and above the 10% allowance. The zero in the main row counts proven cases of excessive loss. The paired outcomes show how often the project totals missed it.

Consider the Amazon Q submissions dated May 9 and July 21. Their overall totals allow any loss count from 0 to 128. Using all 12 project totals narrows that range to 0 through 127. Paired records show 105 shared resolutions. The later one therefore lost 23 of the earlier run's 128 successes, or 17.97%, against an allowance of 12. A reviewer who assumed that the net improvement preserved earlier successes would have approved a switch that failed this criterion.

![Intervals of 0–128 and 0–127 possible lost issues, with 23 observed losses and an allowance of 12](figure.png)

Figure 1. How many of the earlier Amazon Q submission's 128 resolutions could have been lost? Each bar shows the range allowed by the reported totals. Matching issues across runs identifies 23 losses, above the allowance of 12.

## How much can a partial audit decide?

Table 2 gives the probability of each audit outcome as a percentage, averaged across the 872 finite populations. For each population, its complete paired record determines which decision is correct.

| Maximum old successes inspected | Correct decision | Wrong decision | Inconclusive |
|---:|---:|---:|---:|
| 16 | 20.14% | 0.24% | 79.62% |
| 32 | 34.94% | 0.48% | 64.58% |
| 64 | 55.80% | 0.38% | 43.82% |

With a budget of 64, the audit correctly identified excessive loss in 60.13% of draws for the 622 pairs that exceeded the allowance. For the other 250 pairs, it correctly confirmed retention in 45.02% of draws. Weighting those two rates by the number of pairs in each group gives the overall 55.80%. A small sample often leaves the decision open, especially when the actual loss count lies near the boundary. Treating an inconclusive result as a pass would forfeit the stated error control.

## Sensitivity and limits

Tightening the loss allowance to 5% put 817 main-cohort pairs over the limit. Project totals proved excessive loss for 26 of them. At a 20% allowance, 154 pairs exceeded the limit and project totals identified none. We also checked the 10% result on the 466 comparisons whose earlier submission was dated on or after August 13, 2024, when Verified was announced [4]. Of these, 323 exceeded the allowance, and project totals settled the decision for none. Eleven submissions reported generating output for all 500 issues. Restricting both sides to those submissions left 42 qualifying comparisons, of which 22 exceeded the allowance.

Django has enough issues to carry considerable weight in an overall task score. When we removed its 231 issues and kept the same 872 pairs, the number exceeding the 10% allowance rose from 622 to 645. This comparison tests sensitivity to the mix of issues. Selecting a new cohort after removing Django would answer a different question because some pairs would fall short of the five-point score gain.

Each submission contributes one published run. Another run could change which issues it resolved and how much the two runs overlapped. The submissions also differ in their scaffolds, model versions, budgets and reporting practices. Stochastic generation, missing output or a harness result could each account for a recorded loss. Wang and colleagues found that some SWE-bench patches that pass the tests still differ from what developers expected [7]. We did not assess patch semantics. Our measure follows recorded resolutions on matched issues, and our probabilities describe the specified audit of those records. To assess the reliability of a replacement in practice, a team would need repeated paired runs and issue weights that reflect its own work.

## Conclusion

For every primary comparison, a gain of at least five percentage points and score changes for all twelve projects still left open whether the later submission retained enough earlier successes. A publisher with both sets of outcomes can settle that question at little cost by reporting the number of issues the two runs resolved in common. With access to only a sample of paired outcomes, a reviewer can sometimes reach a defensible decision if the audit can also return an inconclusive result. The team considering the switch must choose how much loss it will accept.

## Data and code availability

The companion artifact contains a derived task-by-submission verdict table, source-file identifiers, the analysis code, results for every comparison and audit, and independent checks. The analysis runs offline on the included table using Python's standard library. An optional script reconstructs that table from the pinned public JSON reports.

## Author contributions and writing assistance

Vedant Thaker designed the study and analyzed the results. He selected the research directions and supplied the brief and writing references. OpenAI Codex assisted with the methods, code, literature review and drafting. A local Qwen2.5 model suggested language edits throughout the manuscript.

## References

[1] Z. S. Li, N. N. Arony, A. M. Awon, D. Damian and B. Xu. AI Tool Use and Adoption in Software Development by Individuals and Organizations: A Grounded Theory Study. Author preprint (2024). https://arxiv.org/abs/2406.17325

[2] Y. Wu, Z. S. Li, K. T. Stolee and B. Xu. How Do Developers Interact with AI? An Exploratory Study on Modeling Developer Programming Behavior. Author preprint (2026). https://arxiv.org/abs/2604.16393

[3] C. E. Jimenez and colleagues. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR (2024). https://arxiv.org/abs/2310.06770

[4] OpenAI. Introducing SWE-bench Verified (August 13, 2024). https://openai.com/index/introducing-swe-bench-verified/

[5] F. Liu, Y. Liu, R. Sun, L. Luo and S. Guo. Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead. Author preprint (2026). https://arxiv.org/abs/2609.17394

[6] SWE-bench contributors. SWE-bench Experiments, Verified submissions. Snapshot 40f164d5b8f1d249bf95a6df8b74b577fd8e519d. https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified

[7] Y. Wang, M. Pradel and Z. Liu. Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study. ICSE (2026). https://software-lab.org/publications/icse2026_SWE-bench-correctness.pdf
