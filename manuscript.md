# The issues a higher-scoring coding agent leaves behind

**Vedant Thaker**  
Preprint, not peer reviewed · 30 November 2026

## Abstract

Two Amazon Q submissions illustrate a risk in switching coding assistants. The later submission resolved more issues overall, yet it missed 23 that the earlier submission had resolved. To measure how often gains concealed losses, I matched 51 archived SWE-bench Verified submissions from 2024 on the same 500 issues. Of 872 chronological comparisons with a gain of at least five percentage points, 622 lost more than a tenth of the earlier submission's successes. The median loss was 13.74%. A comparison that preserved both agents' scores within bands of issue difficulty predicted nearly the same median, 13.96%. A separate five-run study on the same benchmark also showed losses when the configuration stayed fixed. A loss is evidence about two recorded outcomes. Distinguishing an unstable success from a lasting regression takes repeat runs. For a particular switch, the public issue lists already identify which cases deserve that follow-up.

## From 128 resolutions to 194

The earlier of two Amazon Q submissions in the SWE-bench archive resolved 128 issues. The later one resolved 194. Every project's total held steady or rose. The later submission kept 105 earlier resolutions, gained 89 and lost 23. Its 13.2-percentage-point improvement and its loss of 17.97% of earlier successes describe the same pair. The first figure tells a team how much the score moved. The second tells it how much of the old coverage disappeared. Joining the two public issue lists identifies the 23 cases to revisit.

SWE-bench evaluates patches for real repository issues [1]. Its Verified subset contains 500 human-filtered cases [2]. The public submission archive already records resolved issue identifiers [3]. Liu and colleagues used those paired verdicts to study the overlap between frontier agents and the difficulty of ranking nearby scores [4]. Here the change is large enough to see on a leaderboard. The question is which earlier resolutions disappear and whether their pattern is unusual for issues of comparable difficulty.

The study contributes three pieces of evidence.

- A count of lost resolutions for every chronological 2024 comparison with a positive score gain, with the choice of gain and loss cutoffs exposed.
- A within-archive comparison that holds fixed each submission's score on cases of similar difficulty.
- A separate same-configuration reference from five actual attempts per issue, which puts a scale on how much coverage can change on a rerun.

![The two Amazon Q submissions share 105 successes and lose 23 earlier successes.](figure.png)

Figure 1. For the May 9 and July 21 Amazon Q submissions, the overall totals allow 0–128 losses. The 12 project totals allow 0–127. The paired verdicts identify 23 losses, above the illustrative allowance of 12.

## Reading the 2024 archive

I included all 51 Verified submission directories with a 2024 date prefix at commit 40f164d5b8f1d249bf95a6df8b74b577fd8e519d [3]. Five reports enumerate the full issue set when their generated and no-generation lists are combined. The five sets agree, and every reported resolution belongs to that set. The resulting 25,500 flags cover 12 projects. A positive flag means the issue appeared on the archived resolved list. A zero includes attempts with no generated output. A submission date orders the records for a hypothetical switch. It does not establish that one system replaced the other in production.

There were 1,028 pairs with strictly increasing dates and a positive net gain. For the main comparison, I required a gain of 25 issues, five points on the 500-issue benchmark, to focus on a visible improvement. I used a loss allowance of one in ten earlier successes because its denominator is easy to interpret. Both settings are analyst choices. A pair with A earlier successes exceeds the allowance if its loss count is strictly greater than floor(A/10). Each pair has equal weight, so a submission can enter several comparisons. The counts below describe this finite archive.

Among the 872 qualifying pairs, 853 lost at least one earlier success. The median pair lost 21 issues. Calculating the loss fraction separately in each pair and then taking the median gives 13.74%. Pooling the denominator instead gives 17,952 losses in 123,552 earlier-success observations, or 14.53%. An issue or a submission can recur in these observations. They are not independent replications.

## How strongly issue difficulty predicts overlap

Consider a reference calculation that keeps both submissions' scores fixed but shuffles which issues the later one solves. For the Amazon Q pair it predicts 78.34 losses, more than three times the 23 observed. It treats every issue as equally interchangeable. The published results offer a way to check that assumption.

For each pair I set aside its two submissions and counted how many of the other 49 resolved each issue. An issue resolved by 2 of the 49 and one resolved by 47 should have different prospects. I grouped the counts into bands of five, from 0–4 through 45–49. Within each band I kept the earlier successes fixed and permuted the later flags while preserving their number. If a band has n issues, a earlier successes and b later successes, its expected losses are a(n − b)/n. Summing this quantity over bands gives the exact permutation mean without simulating any draws. Because the comparison conditions on the later score within every band, it is a retrospective description of overlap. It uses submissions from the whole archive period to measure difficulty.

| Case-mix reference | Median expected loss (% of earlier wins) | Pairs above their own expectation |
|---|---:|---:|
| All issues interchangeable | 50.00 | 0 / 872 |
| Match on software project | 47.25 | 0 / 872 |
| Match on other-submission wins, bands of five | 13.96 | 372 / 872 |
| Match on the exact number of other wins | 13.83 | 405 / 872 |
| Match on project and bands of five | 14.13 | 370 / 872 |

Table 1. Reference expectations condition on both submissions' success counts in each stratum. The observed median for these same pairs is 13.74%. The number in the last column counts pairs strictly above their own expected loss.

Under the five-count bands the median *paired* difference between observed and expected loss was −0.46 percentage points. Its middle half ran from −1.95 to +1.14 points. The Amazon Q expectation fell from 78.34 losses to 32.28. In the archive as a whole, project identity explained little of the gap from the unstratified calculation. Knowing how often other submissions solved the issue brought the reference much closer.

The underlying counts make the difficulty gradient visible. Of 2,182 earlier-success observations on issues that only 0–4 other submissions solved, 1,918 were lost (87.90%). At the other end, on issues that 45–49 others solved, 335 of 22,454 were lost (1.49%). These are pair-by-issue counts and deliberately give frequently compared submissions repeated weight. A team's own issue mix need not resemble either end of the distribution.

## A reference from repeated runs

How often does a success disappear if the configuration stays fixed? Gupta and colleagues ran each configuration in their main Simple Strands Agent sweep five times on every Verified issue [5]. Their experiment allows a check the 2024 archive cannot supply. I used all 21 configurations in that sweep, taking the published pass@1 and pass@2 for the same five attempts and 500 issues from Appendix C, Tables 10 through 13 and Table 16. Appendix B.2, Equation (13), specifies how those rates average over attempts.

Choose an issue uniformly and sample two distinct attempts in order. Write p for pass@1 and u for pass@2, the probability that at least one of the two attempts succeeds. Subtracting the probability that the second attempt succeeds from the probability that either succeeds gives u − p. This leaves only outcomes in which the first attempt succeeds and the second fails. Both positions have marginal success probability p. Conditional on a first success, the loss rate is therefore (u − p)/p. This identity averages ordered pairs of attempts across issues. It recovers a success-weighted rate for each configuration from two published aggregates, up to their displayed rounding. It does not recover the individual lost issue identifiers.

The fixed-configuration loss rates ranged from 2.15% to 15.77%, with a median of 4.63% across the 21 configurations. The three above 10% were GPT-OSS 120B (11.23%), GPT-OSS 20B (14.54%) and Qwen3-Coder 30B (15.77%). Thus even a ten-percent loss can occur without replacing the model or harness. The external runs were generally stronger than the 2024 submissions. Only 13 of the 872 earlier scores fall in the external pass@1 range of 51.36–80.80%. The 2024 comparisons also require a positive gain, while the repeat study weights ordered pairs without selecting their score change. Subtracting the repeat-study median from 13.74% would mix the populations, the selection rules and the denominators. There is no verified same-configuration repeat panel for these 51 records in the inputs analyzed here.

## Sensitivity to the decision rule

At the five-point gain threshold, 817 pairs exceeded a 5% loss allowance, 622 exceeded 10%, 375 exceeded 15% and 154 exceeded 20%. At a fixed 10% allowance, 777 of 1,028 pairs exceeded it when any positive gain qualified. Requiring a gain of at least 100 issues left 199 of 398, and a gain of at least 200 left 6 of 56. Figure 2 shows how both choices change the result. The artifact supplies all 29,997 combinations of a positive integer gain cutoff from 1 to 297 and a whole-percent allowance from 0 to 100.

![Fraction exceeding the loss allowance as each of the two decision thresholds varies.](thresholds.png)

Figure 2. Left, the allowance varies across its full range under three gain cutoffs. Right, the gain cutoff varies with the allowance fixed at 10%. Labels give the number of comparisons remaining at selected cutoffs.

Django supplies 231 of the 500 issues. Removing those cases while keeping the original 872 pairs raised the count above the 10% allowance from 622 to 645. Restricting the comparisons to earlier submissions dated on or after the August 13 Verified announcement left 323 exceedances among 466 pairs. Eleven submissions reported generating outputs for all 500 issues. Requiring both runs to come from those eleven left 22 exceedances among 42 pairs. Each of these checks changes a different part of the comparison.

## What totals and a small audit can establish

The full public issue lists settle the loss count for any archived pair. To see how much information a scoreboard discards, I also analyzed what follows from totals alone. Among N issues, suppose A were resolved earlier and B later. The smallest possible loss is max(0, A − B) and the largest is min(A, N − B). Both endpoints can occur. For separate project scores, sum these bounds across the disjoint projects. Project scores established at least one lost resolution in 358 of the 872 main comparisons. They established which side of the 10% allowance the pair fell on in none.

For comparison with a setting where only some paired flags can be inspected, I evaluated a finite-population audit. Draw earlier successes uniformly without replacement, up to a specified budget. If L of A were lost and m are inspected, the observed loss count X is hypergeometric. Write K = floor(A/10). Declare retention if the lower-tail probability at L = K + 1 is at most 0.05. Declare excessive loss if the upper-tail probability at L = K is at most 0.05. All other observations leave the decision open. The boundary values control each direction of error for an individual pair. The full archived verdicts supply L, so the probabilities can be summed exactly for each pair.

Averaged over the 872 pairs, a budget of 64 checks produced a correct decision in 55.80% of possible samples, a wrong decision in 0.38% and an inconclusive result in 43.82%, weighting each possible sample by its probability. With at most 16 checks, only 20.14% of draws produced a correct decision. For the published benchmark a direct join is easier. The sampling result matters when access to the later verdicts is limited.

## Interpreting a lost resolution

The 2024 archive changes models, scaffolds, budgets and sometimes the availability of generated output at once. An issue that disappears from a resolved list might return on a rerun. The score-matched calculation also assumes exchangeability within difficulty bands, and the other 49 submissions share model lineages and may implement similar tools. A close fit to the permutation mean gives a descriptive account of case mix. It does not identify a cause for any individual loss. Finally, Wang and colleagues showed that some SWE-bench patches that pass their tests still differ from what developers intended [6]. This paper follows the recorded verdict.

For the Amazon Q switch, the actionable result is the list of 23 cases. A team could rerun both configurations on those cases to investigate them, then use paired repetitions on a representative issue sample if it needs an estimate for deployment. The public record already answers which earlier issues disappeared on these runs. It also shows why that answer, by itself, cannot tell the team whether the replacement will keep missing them.

## Materials and contributions

The companion repository includes the binary outcome matrix, source blob identifiers, repeated-run source rates, all derived comparisons, both figures, and independent checks. The analysis and tests run offline with Python's standard library. The plots use Matplotlib.

Vedant Thaker selected the question, designed the study and analyzed the results. OpenAI Codex assisted with the methods and manuscript, wrote and ran analysis code, and checked the sources and calculations for the difficulty-matched and repeated-run comparisons. A locally run Qwen2.5 model supplied targeted wording suggestions during editing of an earlier draft. The calculations in this version can be reproduced from the named public sources.

## References

[1] C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press and K. Narasimhan. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR, 2024. https://arxiv.org/abs/2310.06770

[2] OpenAI. Introducing SWE-bench Verified. August 13, 2024. https://openai.com/index/introducing-swe-bench-verified/

[3] SWE-bench contributors. SWE-bench Experiments, Verified archive. Snapshot 40f164d5b8f1d249bf95a6df8b74b577fd8e519d. https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified

[4] F. Liu, Y. Liu, R. Sun, L. Luo and S. Guo. Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead. ADMA, 2026. https://arxiv.org/abs/2609.17394

[5] G. Gupta, V. Chaturvedi, S. Sengupta, J. Huan and A. Deoras. Dissecting model behavior through agent trajectories. arXiv:2606.17454v3, 2026. Main sweep, Appendix B.2 equation (13) and Appendix C tables 10–13 and 16. https://arxiv.org/pdf/2606.17454v3

[6] Y. Wang, M. Pradel and Z. Liu. Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study. ICSE, 2026. https://software-lab.org/publications/icse2026_SWE-bench-correctness.pdf
