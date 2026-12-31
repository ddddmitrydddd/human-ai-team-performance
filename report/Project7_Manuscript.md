# Human–AI Team Performance

*An AI-Assisted Empirical Reanalysis*

## Abstract

In a competitive arithmetic experiment, teams in the AI condition scored 0.579 points lower on a five-point scale, yet won 10.70 percentage points more often. The scoring rule helps explain this apparent contradiction. Assigned teammates had lower scores in the AI condition, as did assigned opponents. Participants’ own scores differed by only −0.029 points (95% CI −0.166 to 0.107). Team scores alone therefore provide limited evidence about individual commitment.

## Research question and design

How much of the team score gap came from participants’ own answers? Winter’s (2025) dataset describes an online experiment with individual, team and delegation rounds. Participants competed under human or AI conditions. The team round paired each participant’s score with an assigned teammate score. A win required the rounded team average to exceed the assigned opponent score. A tie counted as a non-win.

## Sample

Study 1 contained 1,988 records. Excluding four marked CONSENT_REVOKED left 959 participants in the human condition and 1,025 in the AI condition. Round labels identify each task regardless of presentation order. The archived run checked score reconstruction before filtering and calculated estimates after exclusion.

## Statistical methods

The primary descriptive contrasts are AI minus human group means. Welch two-sample t tests provide unequal-variance 95% confidence intervals. Cohen’s d uses pooled sample standard deviations. Binary outcomes are represented as proportions and analyzed with the same mean-difference method. The team score is the rounded average of the participant and assigned teammate scores. Its difference decomposes into half the own-score difference, half the teammate-score difference and the residual rounding difference. A stratified participant bootstrap (10,000 draws, seed 20261229) estimates percentile intervals for these components. All analyses are retrospective and exploratory; no multiplicity correction or session clustering is applied.

\newpage

## Results

All differences subtract the human condition mean from the AI condition mean. Calculations use unrounded values. Intervals in the table use Welch’s method.

| Score | Human | AI | Difference | 95% CI |
|:---|---:|---:|---:|---:|
| Individual round | 3.330 | 3.294 | -0.036 | [-0.166, 0.095] |
| Own team round | 2.682 | 2.653 | -0.029 | [-0.166, 0.107] |
| Assigned teammate | 2.938 | 1.752 | -1.186 | [-1.309, -1.064] |
| Assigned opponent | 2.962 | 1.813 | -1.150 | [-1.275, -1.025] |
| Combined team | 2.800 | 2.220 | -0.579 | [-0.676, -0.483] |

The combined score gap was substantial (Cohen’s d = −0.530, p < .001). The participant’s own score showed little separation (d = −0.019, p = .674). The change from individual to team task differed by 0.007 points across conditions (95% CI −0.119 to 0.132).

## Components of the team score gap

![Contributions to the score difference with 95% bootstrap intervals.](../figures/decomposition.png){width=86%}

The scoring rule gives each component half weight before rounding. The participant contributed −0.0146 points to the gap and the assigned teammate contributed −0.5931. Rounding offset 0.0285 points. The teammate component therefore exceeded the net gap. Bootstrap intervals in the figure differ slightly from the Welch intervals above.

\newpage

## Wins and secondary outcomes

The AI condition won 47.51% of contests, compared with 36.81% in the human condition (difference 10.70 percentage points, 95% CI 6.38 to 15.03). The assigned opponent scored 1.150 points lower on average in the AI condition. An easier opponent can allow a lower team score to win. These comparisons do not isolate the effect of opponent assignment.

Delegation was 53.07% versus 49.43% (difference +3.65 percentage points, p = .105). Attempts averaged 4.428 versus 4.392 (p = .428). Accuracy among those attempting at least one question (1,965 participants) was 60.53% versus 61.15% (p = .670). Full completion was 68.59% versus 66.21% (p = .261). Blank answers are treated as zero attempts. These measures are indirect indicators, not validated measures of commitment.

## Limitations

The collective gap is a mathematical consequence of the scoring components; it does not identify a psychological mechanism. The condition bundles counterpart identity with assigned scores and competitive incentives. Similar observed human scores do not establish equivalence without a justified margin, nor do they rule out motivation effects. Study 2 is excluded: the supplied CSV has the same 1,988 identifiers and 196 of 198 columns identical to Study 1, differing only in timestamps and seeds. This is a local archive finding, not evidence of misconduct.

The dataset documents one session. Participant-level intervals assume independent observations. The assignment procedure and published interpretation were not independently verified. This exploratory analysis cannot establish novelty or a causal mechanism.

## Conclusion

The strongest finding is arithmetic. Assigned teammates account for most of the team score difference. The individual estimate remains compatible with modest differences in either direction.

## Reproduction and source

The accompanying repository provides analysis/run.py and aggregate results. The archived run used the original ZIP. Final checks used the saved aggregates. See data/README.md for the required source checksum.

Winter, J. (2025). *Performance in Human-AI Teams: Experimental Evidence on Commitment Deficits Under Competition* (Version 1) [Data set]. Mendeley Data. <https://doi.org/10.17632/y7yhxyf89c.1>
