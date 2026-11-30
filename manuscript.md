# A difficulty-matched reference for lost passes on SWE-bench Verified

**Vedant Thaker**  
Preprint, not peer reviewed · 30 November 2026

## Abstract

On SWE-bench Verified, a higher-scoring submission often missed issues an earlier one had passed. I compared 51 submissions dated in 2024. Across the 872 chronological pairs gaining at least five percentage points, the median loss was 13.74% of the earlier passes. Reassigning later passes among issues of similar difficulty, conditional on both submissions’ scores in each band, gave a median expectation of 13.96%. Of the 872 observed loss counts, 786 fell inside their pair’s central 95% reference range, 65 below and 21 above. More pairs retained unexpectedly many passes than unexpectedly few. Which peers supplied the difficulty measure mattered. Excluding peers with either endpoint’s known model providers raised the expected median to 20.14% on 126 eligible pairs, against 13.74% observed. The reference treats issues as exchangeable within bands. A count inside the range gives little reason to single out that pair on its loss count alone, but a specific earlier fix could still have regressed. The archive identifies the issues to rerun.

## Were 23 losses unusual?

The May Amazon Q submission passed 128 of the 500 Verified issues. The July submission passed 194. Both numbers are consistent with every May success surviving. The two issue lists show what happened. July kept 105 of May’s passes, gained 89 and lost 23. A team can decide it cares about all 23. A different question is whether July lost more cases than one would expect given which issues other agents usually solve.

SWE-bench tests proposed patches on real repository issues [1]. Verified is its 500-issue, human-filtered subset [2]. The 2024 records are useful here because they contain issue-level verdicts for many systems on a common set [3]. Liu and colleagues use shared outcomes to examine how finely one can rank nearby frontier scores [4]. I restrict attention to historical pairs with a sizable gain, then ask how much overlap survives once the relative difficulty of the issues is taken into account.

A calculation that treats all 500 issues alike predicts 78.34 losses for Amazon Q. If nearly everyone solves an issue, May and July can both pass it without sharing anything peculiar to Amazon Q. Grouping by how many *other* submissions passed each issue cuts the expectation to 32.28. Under that reference the middle 95% of counts run from 27 to 38. The observed 23 falls below even that range (Figure 1).

![Distribution of the number of lost May resolutions under the difficulty-matched reference, with the observed 23 marked.](figure.png)

Figure 1. May 9 and July 21 Amazon Q submissions. Bars give the probability of each loss count when July’s passes are reassigned within difficulty bands. Dark bars span the central 95% reference range. The line marks the observed count. Bars below 0.01% probability are omitted apart from the observed position.

## Reading a pair from the archive

I included all 51 Verified submission directories with a 2024 date prefix at snapshot 40f164d5b8f1d249bf95a6df8b74b577fd8e519d [3]. Five reports enumerate all 500 issues in their generated and no-generation lists. These five lists agree and cover every reported resolution. That gives 25,500 binary outcomes across 12 projects. A pass means the issue appeared in the submission’s resolved list. Absence includes both a failed attempt and a missing output.

Dates put the submissions in order, including pairs from different vendors. Of the 1,028 strictly ordered pairs with a positive gain, 872 gained at least 25 issues (five percentage points). None of these comparisons establishes that a team upgraded between the two systems. The same submission can occur in many pairs.

For each pair I divide the number of earlier passes that disappeared by the number of earlier passes. For Amazon Q that is 23/128, or 17.97%. In the 872-pair panel, 853 lost at least one pass. The median pair lost 21 issues and the median loss *rate* was 13.74%. Pooling the observations instead gives 17,952 losses among 123,552 earlier passes, or 14.53%. The pooled calculation gives more weight to pairs with higher starting scores.

## A reference for the amount of overlap

I set aside the two submissions in a pair and counted how many of the other 49 passed each issue. Counts from 0 to 4 form one band, 5 to 9 another, and so on up to 45–49. Within a band, keep the earlier outcomes in place and distribute the observed number of later passes uniformly over the issues. A band with n issues, a earlier passes and b later passes then contributes a(n − b)/n expected losses. Sum across bands for the pair. This calculation uses the later submission’s score in *every band* and draws on records from the whole year. It describes overlap after the event.

| Case-mix reference | Median expected loss (% of earlier wins) | Pairs above their own expectation |
|---|---:|---:|
| All issues interchangeable | 50.00 | 0 / 872 |
| Match on software project | 47.25 | 0 / 872 |
| Match on other-submission wins, bands of five | 13.96 | 372 / 872 |
| Match on the exact number of other wins | 13.83 | 405 / 872 |
| Match on project and bands of five | 14.13 | 370 / 872 |

Table 1. Each row uses the same 872 pairs. The reference preserves each submission’s pass total within each group named in that row. For comparison, the median observed loss was 13.74% of earlier passes.

The median expected loss under the five-count bands was 13.96%. Subtracting the expectations pair by pair gives a median difference of −0.46 percentage points, with the middle half from −1.95 to +1.14 points. Software project alone gave a median expectation of 47.25%. The distinction shows up at the extremes. On issues with at most four peer passes, 1,918 of 2,182 earlier passes disappeared (87.90%). On issues with at least 45 peer passes, 335 of 22,454 disappeared (1.49%). Each denominator counts pair–issue observations, so one issue can contribute many times.

Close medians can hide individual pairs. To check this, I computed a reference range for every pair. If exactly x earlier successes disappear in a band, the later passes have to cover a − x of the a earlier successes, with the remaining b − a + x among the n − a earlier failures. I counted these assignments, combined independent band draws by convolution, and took the first counts reaching cumulative probabilities 0.025 and 0.975. No simulation was required. The observed count lay inside the inclusive range for 786 pairs, below it for 65, and above it for 21. A loss count below the interval means the two systems retained more common passes than this shuffling rule usually allows. The outcomes inside a band are sampled without replacement, so its fixed pass total makes issue flags dependent. The assumption is that, given that total, every placement of the later passes is equally likely. Systems that share a model or tool can violate it.

Integer endpoints matter. Averaging each pair’s actual probability outside its inclusive bounds gives 1.48% below and 1.53% above under the reference, compared with 65/872 (7.45%) and 21/872 (2.41%) observed. A nominal 2.5% in each tail would ignore the endpoints’ positive probability. These pairs reuse the same submissions, so the counts do not give 872 independent tests.

## Which issues supplied the losses?

The 87.90% loss rate in the hardest band sounds dominant until its denominator is put back. That band supplied 1,918 of the 17,952 losses (10.68%). The two hardest bands together supplied 4,227 (23.55%), even though they accounted for just 5,639 of 123,552 earlier passes (4.56%). The largest individual contribution came from the 25–29 band, with 2,810 losses (15.65%). There were enough earlier successes there to lose many cases even at its lower loss rate. These counts refer to repeated pair–issue observations. A single benchmark issue can move between bands as a different pair is held out.

![Ten bands of peer solve counts and their shares of the 17,952 recorded losses.](loss_shares.png)

Figure 2. Share of the pooled loss count contributed by each difficulty band. The labels count lost earlier passes. The two darkest bars cover issues passed by fewer than ten of the other 49 submissions. OpenAI later selected issues on which one model struggled across repeated attempts [8]. The two selection rules measure different kinds of difficulty.

## Which peers define difficulty?

The archive identifies the agent project for all 51 records, names its organization for 19 and gives enough model information to assign a provider set for 32 [3]. I first excluded peers from either endpoint’s system family. An explicit agent organization defines the family when available. Otherwise I used the named agent project and grouped documented version or spelling variants. This removes visible relatives even for systems with undisclosed models.

I also tested two narrower definitions. One uses only records with an explicit agent organization and removes peers from either endpoint’s organization. The other uses only records with identifiable model providers and removes any peer sharing a provider with either endpoint, including multi-provider systems. I left the provider unassigned for undisclosed or conflicting records. The archive, for example, labels Lingma’s provider as OpenAI while naming a Lingma model and listing no provider-confirming model ID. For both checks I required the two endpoints to have the relevant labels and at least ten eligible peers to remain after exclusion. The artifact lists the source metadata blob and coding decision for every record.

For a pool of m peers, the possible counts from zero through m are divided into ten bands. A count k goes in band floor(10k/(m + 1)), which recovers the original bands of five at m = 49. A smaller panel still measures difficulty more coarsely. A final check uses only records dated strictly before the earlier submission and requires at least 20 peers. The directory prefix orders submissions and does not establish when a verdict first became public.

| Peer pool | Pairs | Peers | Observed (%) | Original (%) | Restricted (%) | Below / inside / above |
|---|---:|---:|---:|---:|---:|---:|
| Different system families | 872 | 43–49 | 13.74 | 13.96 | 14.21 | 69 / 787 / 16 |
| Different named agent organizations | 117 | 11–17 | 13.89 | 14.26 | 17.04 | 29 / 88 / 0 |
| Disjoint named model providers | 126 | 10–29 | 13.74 | 14.66 | 20.14 | 74 / 52 / 0 |
| Peers dated before the earlier record | 287 | 20–46 | 12.74 | 13.65 | 15.63 | 107 / 179 / 1 |

Table 2. The observed and original-reference medians use exactly the pairs eligible in each row. The final column gives observed counts below, inside and above the restricted reference’s central range. For the organization and model-provider checks the repository also reports a second baseline using all known peers on the same pairs, before excluding relatives.

Removing the same system families changed the median expectation only slightly, from 13.96% to 14.21% on all 872 pairs. The model-provider result was different. On its 126 eligible pairs, the observed median was 13.74%. The expectation was 14.66% with all 49 peers, 15.59% using all peers with known providers and 20.14% after excluding providers shared with either endpoint. In that last comparison, 74 of 126 pairs lost fewer passes than the lower bound.

Removing related models also reduces the number of peers. As a check, I drew 32 random peer pools per pair, each the size of its excluded-provider pool, from the peers with known providers. The median of the pairwise mean expected rates was 16.67%. A smaller pool therefore shifted the reference in the same direction, but random thinning did not reproduce the whole shift. Earlier-only peers gave 15.63%, against 14.28% under random thinning of all 49 peers to the same sizes. These comparisons show how the choice of peers changes the difficulty measure. They cannot separate shared training, differences in peer strength and other differences among submissions.


## What a second attempt changes

The archive supplies one verdict per configuration and issue. Gupta and colleagues ran 21 configurations in their main Simple Strands Agent sweep five times on each Verified issue [5]. Their equation (13) on p. 30 defines pass@k. Tables 10–13 and 16 on pp. 78–82 give the two Verified rates used here. Later additions to their sweep are excluded.

Pick an issue uniformly, then draw two distinct attempts in order. Let p be pass@1 and u be pass@2, the probability that either attempt succeeds. Removing the cases where the second succeeds from all cases where either succeeds leaves exactly the cases where only the first succeeds. Their probability is u − p. Thus (u − p)/p is the fraction of first successes lost on the second attempt, recoverable from the published rates up to rounding.

Across the 21 fixed configurations the median loss rate was 4.63%, with a range of 2.15–15.77%. The three configurations above 10% loss also had the three lowest pass@1 scores in the sweep. Figure 3 shows all 21 points. The rank correlation was −0.94 (Spearman, average ranks for ties). The vertical coordinate already contains pass@1 in its denominator and cannot exceed (1 − p)/p. The configurations also differ in model and training. A downward association here cannot supply missing repeats for 2024 agents.

![Repeat loss rate versus pass@1 for each of the 21 fixed configurations.](repeat_scatter.png)

Figure 3. Each point is one main-sweep configuration from Gupta et al. [5], using five attempts per issue. The labelled configurations lost more than 10% of earlier passes. Both axes come from the same published attempt aggregates.

Only 13 of the 872 earlier scores in the historical pairs fell within the external pass@1 range of 51.36–80.80%. The repeat calculation also includes all ordered draws, whereas the historical panel selects pairs where the later score improved. Subtracting 4.63% from 13.74% would give a number with no defensible interpretation as the cost of switching. The repeatability of those particular 2024 submissions remains unknown.

## How the scoring rule changes the answer

Suppose that losing more than a tenth of earlier passes warrants review. At the five-point gain cutoff, 622 of 872 pairs crossed that line. Keeping the gain cutoff fixed and moving the loss allowance to 5%, 15% or 20% gave 817, 375 or 154 exceedances. Conversely, with the allowance at 10%, 777 of 1,028 pairs crossed it for any positive gain. Of the pairs gaining at least 100 issues, 199 of 398 crossed it. For gains of at least 200 issues the count fell to 6 of 56. The full grid covers 297 gain cutoffs and 101 loss allowances (29,997 combinations).

![How the proportion exceeding the loss allowance changes with the gain and loss cutoffs.](thresholds.png)

Figure 4. Left, change the allowance at three minimum gains. Right, change the minimum gain at a 10% allowance. Labels report how many comparisons remain at selected cutoffs.

Django accounts for 231 of the 500 issues. Omitting those issues but holding the original 872 pairs fixed raised the 10% exceedance count from 622 to 645. Keeping only pairs whose earlier date was on or after the August 13 Verified announcement gave 323 of 466. Requiring both submissions to be among the eleven that reported generating output for every issue gave 22 of 42.

Aggregate scores leave considerable room for error. With A earlier passes, B later passes and N issues, the loss can be as small as max(0, A − B) or as large as min(A, N − B). Both endpoints are attainable. Apply the same bounds within each project and add them. Project scores prove at least one loss in 358 of the 872 pairs. They settle the 10% rule for none.

The repository also evaluates a setting where only a sample of earlier passes can be checked. For a pair with A earlier passes and L losses, a uniform sample without replacement has a hypergeometric loss count. With K equal to the integer part of A/10, use a lower-tail test at L = K + 1 for retention and an upper-tail test at L = K for excess loss, each at 0.05. At a budget of up to 64 checks, averaging the exact sampling probabilities over the 872 pairs gives 55.80% correct decisions, 0.38% wrong and 43.82% inconclusive. With up to 16 checks, 20.14% were correct. The released issue lists already settle these historical cases by a direct join.

## Before treating a lost pass as a regression

The May patch might never have fixed the issue. Wang and colleagues found discrepancies between apparently passing patches and the intended behavior [6]. In SWE-ABS, strengthened tests rejected 2,184 of 11,041 previously passing patches (19.78%) from 30 leaderboard agents [7]. In their manual review the authors found overfitted assertions on 53 of 500 issues. They revised or removed those assertions before reporting the 2,184 rejections (Section 4.4.1 and Table 2). Neither the rejection rate nor any individual verdict in that experiment establishes how many of the 23 May patches were correct.

The July patch might also have been unfairly rejected. OpenAI reviewed 138 of 500 Verified issues selected because a model struggled to solve them consistently. It reported material problems in 59.4% of that selected set and found evidence of prior exposure to some problems in each frontier model it examined [8]. The audit explains why a tally from Verified is a poor choice for ranking current frontier systems. For this historical question the same public verdicts serve a narrower purpose. They preserve exactly which results changed on a common set of issues.

For the Amazon Q case, start with the 23 public issue IDs. Inspect both patches against the requested behavior and distinguish a missing output from a failed test. If the two configurations can be recovered, run both repeatedly on the same issues with matched budgets and harness settings. Include repetitions of each configuration against itself. Count a loss specific to the replacement only after examining the earlier fix and measuring how often each configuration succeeds. Those 23 cases were selected because their verdicts changed. A decision about a team’s workload requires a separately chosen sample of its issues, including cases where the archived verdicts agreed. This study performed the archive comparison and leaves that deployment experiment open.

## Reproducing the calculations

The repository contains the outcome matrix, source blob identifiers, repeat-rate inputs, per-pair expectations and central ranges, the peer metadata and restricted ranges, four figures and the Amazon Q audit list. The analysis and tests run offline with Python’s standard library. The optional source check reconstructs the matrix from all 51 reports. A two-report variant maps the 23 audit keys back to public issue IDs. Matplotlib draws the figures. The README gives the commands.

## Author contributions

I am the sole author. I designed the study, directed the development of the methods, and interpreted the results. I led the drafting and revision of the manuscript and take responsibility for its final content. OpenAI Codex wrote and ran the analysis code under my instructions and ongoing supervision. I also used Codex to work out details of the methods and produce draft text. A local Qwen2.5 model suggested line edits to an earlier draft.

## References

[1] C. E. Jimenez, J. Yang, A. Wettig, S. Yao, K. Pei, O. Press and K. Narasimhan. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR, 2024. https://arxiv.org/abs/2310.06770

[2] OpenAI. Introducing SWE-bench Verified. August 13, 2024. https://openai.com/index/introducing-swe-bench-verified/

[3] SWE-bench contributors. SWE-bench Experiments, Verified archive. Snapshot 40f164d5b8f1d249bf95a6df8b74b577fd8e519d. https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified

[4] F. Liu, Y. Liu, R. Sun, L. Luo and S. Guo. Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead. Camera-ready arXiv:2609.17394v1, 2026. The authors report acceptance at ADMA 2026. https://arxiv.org/abs/2609.17394v1

[5] G. Gupta, V. Chaturvedi, S. Sengupta, J. Huan and A. Deoras. Dissecting model behavior through agent trajectories. arXiv:2606.17454v3, 2026. Main sweep, Appendix B.2, equation (13), p. 30. Appendix C, Tables 10–13 and 16, pp. 78–82. https://arxiv.org/pdf/2606.17454v3

[6] Y. Wang, M. Pradel and Z. Liu. Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study. ICSE, 2026. https://software-lab.org/publications/icse2026_SWE-bench-correctness.pdf

[7] B. Yu and colleagues. SWE-ABS: Adversarial Benchmark Strengthening Exposes Inflated Success Rates on Test-based Benchmark. ICML 2026, Proceedings of Machine Learning Research 306, pp. 149974–150011. https://proceedings.mlr.press/v306/yu26b.html

[8] OpenAI. Why SWE-bench Verified no longer measures frontier coding capabilities. February 23, 2026. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/
