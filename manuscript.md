# When a higher coding-agent score hides lost resolutions

**Vedant Thaker**  
Working paper · 30 November 2026

## Abstract

A team switching coding assistants may gain on the leaderboard and lose coverage of issues its current tool solves. The score gives the net change. We ask whether scores broken down by software project reveal the second. We paired the reported outcomes of 51 submissions dated 2024 on the 500 SWE-bench Verified issues. In 872 chronological comparisons the later submission resolved at least 25 more issues overall. In 622 of those comparisons it lost more than one in ten of the earlier submission's successes. Even with separate resolution counts for all 12 software projects, every one of the 872 comparisons admitted outcomes on both sides of that retention threshold. When paired records were available for a random sample of up to 64 earlier successes, an exact finite-population audit gave the correct threshold decision in 55.80% of draws on average, a wrong decision in 0.38% and an inconclusive result in 43.82%. The result concerns recorded benchmark verdicts. For a named replacement, publishing one additional count, the number resolved by both submissions, would settle the retention question on this benchmark.

## The decision behind a score gain

A later Amazon Q submission in the SWE-bench archive resolved 194 issues, compared with 128 for an earlier submission. A reviewer who sees only the total knows the net gain. To see what was lost requires pairing outcomes on the same issues. The later run gained 89 resolutions and lost 23. No project's total declined. A practitioner whose work resembles one of the lost cases has a reason to care about this transfer even though the overall score increased by 13.2 percentage points.

Work on AI adoption in software engineering motivates asking what comparison an organization can defend before switching tools. Li and colleagues studied adoption through practitioner interviews and a survey [1]. Wu and colleagues examined intentions, actions, tools and emotions during AI-assisted programming [2]. Those studies address the people making and using a tool choice. Here, the object of study is the narrower record available to someone explaining that choice. A benchmark cannot tell which losses matter to a particular developer, but it can tell whether a selected run preserved earlier benchmark successes when its outcomes are paired.

SWE-bench evaluates software issue resolution using repository tests [3]. Its Verified split contains 500 human-filtered instances [4]. Liu and colleagues have already used paired verdicts to study nesting, scaffold comparisons and the ability to order nearby leaderboard entries [5]. Our question concerns a different decision. Given a later system with a substantial positive score gap, can a reviewer establish that losses among earlier successes stay below an explicit allowance? We compare increasingly informative disclosures against the recorded event on the whole benchmark. This approach also distinguishes an audit that returns a negative decision from an audit that simply lacks enough information.

## Data and comparison population

The source is the official SWE-bench experiments repository at commit 40f164d5b8f1d249bf95a6df8b74b577fd8e519d [6]. We included all 51 Verified submission directories whose date prefix falls in 2024. For each directory we extracted the identifiers in its archived resolved list. Five reports identify the entire test universe through the union of generated and no-generation records. These five sets agree exactly, and every reported resolution in all 51 submissions belongs to that common set. The resulting matrix contains 25,500 binary outcomes on 500 issues from 12 projects. Django contributes 231 issues and SymPy 75. The remaining ten projects contribute 194 in total.

A one means that the submitted run recorded a resolution. A zero covers any issue outside its resolved list, including missing generations. The archive contains individual submissions, some with shared developers, models or tools. Dates order archive labels and do not establish that a later run is the production successor of an earlier one. We use them to frame a hypothetical substitution. Score ranges in this historical panel span 14 through 311 resolved issues. The window makes the evidence inspectable and excludes later systems from any performance claim.

We considered pairs with strictly increasing dates and a positive net gain. There were 1,028 such comparisons. The main cohort requires a gain of at least 25 of the 500 issues, or five percentage points. That filter yields 872 comparisons. The hypothetical acceptance criterion requires retention of at least 90% of the earlier successes. Both cutoffs are analyst-selected decision thresholds. Every eligible pair receives equal weight, including pairs sharing a submission. We make no independence assumption across pairs and use no pair-level significance test.

## What is identifiable from totals?

For one comparison, let N denote the number of issues, A the number resolved earlier, and B the number resolved later. Let L count earlier resolutions absent from the later run and G count later resolutions absent from the earlier run. The observable score gap gives G minus L. It leaves both terms unknown.

With only the two totals, the sharp lower bound for L is max(0, A - B). It is attained by nesting the smaller success set within the larger one. The sharp upper bound is min(A, N - B). It is attained by placing as many earlier successes as possible in the later failure set. If the reports give totals by project, apply the same calculation within each project and add the lower and upper bounds separately. The projects partition the benchmark, so the proposed placements can be realized independently in each project. These are logical bounds for the finite data, without an assumption of random sampling or independent solver errors.

The allowable loss count is K = floor(A / 10). An interval wholly at or below K certifies retention. A lower bound above K certifies an excessive loss. Other intervals leave the decision open. Complete paired records yield the exact value of L. Equivalently, if the publisher can disclose how many issues both runs resolved, subtracting that overlap from A yields L directly. The closest published comparison [5] motivates such paired reporting. The contribution here is to measure what the coarser project summaries actually buy for a directional retention decision.

## An audit when only some outcomes can be joined

A reviewer with the list of earlier successes can select m of them uniformly without replacement and check each later outcome. This mode requires a frame of earlier successes and access to the corresponding later flags. Project totals alone do not supply either. The experiment considers budgets of 16, 32 and 64 checks, taking a census if the earlier run solved fewer issues than the budget. One check is retrieval of one paired verdict. We do not assign an execution time, a token cost or a charge for human review.

Given the actual L, the number X of observed losses has a hypergeometric distribution with population A, marked count L and draw count m. A small X supports retention. The reviewer declares retention only if the probability of X or fewer at L = K + 1 is at most 0.05. A large X supports excess loss. The reviewer declares excess only if the probability of X or more at L = K is at most 0.05. Otherwise the result is inconclusive. These boundary populations have the largest probability of a wrong declaration among the populations on their respective sides. The calculation controls the directional error for a single comparison. It does not control a simultaneous error rate for 872 decisions.

For each recorded comparison we know L, so we sum the probability of every possible sample count under that L. Table 2 averages those exact probabilities. No artificial run outcomes, repeated agent invocations or Monte Carlo samples enter the audit.

## How much earlier coverage disappears?

Table 1 gives the observed losses and what a reviewer could establish by project totals. The denominator in each row is all chronological comparisons reaching the indicated net gain. Interval width is measured in issue counts and medians are taken separately for each disclosure.

| Minimum net gain | Pairs | Median earlier successes lost | Actually above 10% loss | Proven above 10% by project totals | Median width, global / project |
|---|---:|---:|---:|---:|---:|
| 1 issue | 1,028 | 23 | 777 | 6 | 144 / 137 |
| 25 issues | 872 | 21 | 622 | 0 | 135 / 129 |
| 50 issues | 691 | 16 | 449 | 0 | 129 / 124 |

In the main cohort, 853 of 872 pairs lost at least one earlier success. The median loss fraction was 13.74% of earlier successes, calculated within each pair before taking the median. Project totals proved that at least one loss occurred in 358 pairs. In the other 514, every project's total stayed level or increased. Project summaries narrowed the sharp interval by a median of six issues across comparisons, yet every interval still crossed the 10% decision threshold. Thus the zero in the main row reflects a real limit of the disclosure. It does not indicate that qualifying comparisons usually preserved coverage.

The two Amazon Q rows illustrate the calculation. The archive labels are May 9 and July 21. Given the early and late totals alone, any loss count from 0 to 128 is possible. The 12 project totals narrow that interval to 0 through 127. Paired records show 105 shared resolutions. The actual loss is 23 of 128, or 17.97%, compared with an allowance of 12. Assuming that every net improvement carries forward earlier successes would give the wrong decision for this substitution.

![Intervals of 0–128 and 0–127 possible lost issues, with 23 observed losses and an allowance of 12](figure.png)

Figure 1. Possible losses among the earlier Amazon Q submission's 128 resolutions. The bars show the range consistent with each summary. Pairing both runs on the same issues identifies 23 losses, exceeding the 12-issue allowance.

## How much can a partial audit decide?

Table 2 reports probabilities in percent, averaged over the 872 finite populations. Correct and wrong decisions are evaluated against the complete paired outcomes from the same population.

| Maximum old successes inspected | Correct decision | Wrong decision | Inconclusive |
|---:|---:|---:|---:|
| 16 | 20.14% | 0.24% | 79.62% |
| 32 | 34.94% | 0.48% | 64.58% |
| 64 | 55.80% | 0.38% | 43.82% |

At a budget of 64, the audit correctly signalled excessive loss in 60.13% of draws for the 622 pairs exceeding the allowance. For the other 250, it correctly confirmed retention in 45.02% of draws. Averaging those conditional probabilities in proportion to their cohort counts gives the 55.80% result. A small sample frequently supports neither decision, particularly when the actual loss count lies near the boundary. An organization that treats every inconclusive audit as a pass would no longer enjoy the stated error control.

## Sensitivity and limits

At a stricter 5% loss allowance, 817 main-cohort pairs exceeded the limit and project totals proved excess in 26. At a 20% allowance, 154 exceeded the limit and project totals proved excess in none. The 10% finding also persists after restricting the cohort to 466 comparisons whose earlier archive label is on or after August 13, 2024, the date of the Verified announcement [4]. Of these, 323 exceeded the allowance and project totals alone decided none. Eleven submissions report generating outputs for all 500 issues. Restricting both sides to those submissions leaves 42 qualifying comparisons, of which 22 exceeded the allowance.

Django's large share gives it substantial weight in a task-level score. Removing its 231 issues while keeping the same 872 comparison pairs changes the number exceeding the 10% allowance from 622 to 645. This is a sensitivity to case composition. Selecting a new cohort after removing Django would answer a different question, since some pairs would cease to meet the five-point score-gain condition.

The verdicts come from one published run per submission. Repeated runs could change individual outcomes and overlap. The panel spans different scaffolds, model versions, budgets and submission practices. A recorded loss can result from stochastic generation, missing output or a harness outcome. Wang and colleagues demonstrated that some SWE-bench test-passing patches disagree with developer expectations [7]. We did not judge patch semantics. The target quantity is persistence of recorded benchmark resolutions on matched issues, and the probabilities apply only to the specified audit of those records. Measuring the reliability of an actual replacement would require paired repeated runs and issue weights grounded in the adopting team's work.

## Conclusion

Reporting a five-point gain and twelve project score changes left the retention decision open for every primary comparison. A publisher that has already evaluated both runs can settle it cheaply by reporting their shared-resolution count. A reviewer with partial paired access can also reach a defensible decision in some cases, provided the audit may return an inconclusive result. Choosing the allowance still belongs to the team making the replacement.

## Data and code availability

The companion artifact includes a derived task-by-submission verdict table, source-file identifiers, analysis code, all comparison and audit results, and independent checks. It requires only Python's standard library. The optional reconstruction script uses the pinned public JSON reports. The routine analysis reads the included table offline.

## Research and writing assistance

Vedant Thaker selected the research directions and provided the project brief and writing references. OpenAI Codex assisted with the study design, code, analysis, literature review and manuscript. A locally run Qwen2.5 model provided wording suggestions for the abstract and introduction. Numerical claims were checked against the archived results.

## References

[1] Z. S. Li, N. N. Arony, A. M. Awon, D. Damian and B. Xu. AI Tool Use and Adoption in Software Development by Individuals and Organizations: A Grounded Theory Study. Author preprint (2024). https://arxiv.org/abs/2406.17325

[2] Y. Wu, Z. S. Li, K. T. Stolee and B. Xu. How Do Developers Interact with AI? An Exploratory Study on Modeling Developer Programming Behavior. Author preprint (2026). https://arxiv.org/abs/2604.16393

[3] C. E. Jimenez and colleagues. SWE-bench: Can Language Models Resolve Real-World GitHub Issues? ICLR (2024). https://arxiv.org/abs/2310.06770

[4] OpenAI. Introducing SWE-bench Verified (August 13, 2024). https://openai.com/index/introducing-swe-bench-verified/

[5] F. Liu, Y. Liu, R. Sun, L. Luo and S. Guo. Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead. Author preprint (2026). https://arxiv.org/abs/2609.17394

[6] SWE-bench contributors. SWE-bench Experiments, Verified submissions. Snapshot 40f164d5b8f1d249bf95a6df8b74b577fd8e519d. https://github.com/SWE-bench/experiments/tree/40f164d5b8f1d249bf95a6df8b74b577fd8e519d/evaluation/verified

[7] Y. Wang, M. Pradel and Z. Liu. Are “Solved Issues” in SWE-bench Really Solved Correctly? An Empirical Study. ICSE (2026). https://software-lab.org/publications/icse2026_SWE-bench-correctness.pdf
