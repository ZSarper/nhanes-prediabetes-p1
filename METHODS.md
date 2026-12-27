# Methods | NHANES 2017–2018

## Study question

Among adults aged 20 or older who reported no diabetes diagnosis and had HbA1c below 6.5%, how did the odds of HbA1c-defined prediabetes vary with measured BMI? This cross-sectional analysis compares participants at the time of the survey. It cannot establish which came first or measure future diabetes risk.

## Data preparation

[prepare_data.py](prepare_data.py) reads four public NHANES files using pandas. It uses local XPT files when available and otherwise reads them from CDC. Starting with demographics (DEMO_J), it left-joins body measurements (BMX_J), glycohemoglobin (GHB_J) and the diabetes questionnaire (DIQ_J) by participant ID (`SEQN`). Each merge checks one-to-one key uniqueness. The [CDC documentation links](README.md#data) and [project codebook](results/nhanes_codebook.csv) describe the source variables.

## Participant selection

Counts are unweighted. Each exclusion applies only to participants remaining after the preceding step.

| Criterion applied | Excluded at step | Remaining |
|---|---:|---:|
| Demographic records | — | 9,254 |
| Age at screening ≥20 years | 3,685 | 5,569 |
| Answered “No” to the diabetes diagnosis question (`DIQ010 = 2`) | 1,052 | 4,517 |
| Both BMI and HbA1c available | 523 | 3,994 |
| HbA1c <6.5% | 146 | 3,848 |

The questionnaire criterion excluded 876 “Yes”, 172 “Borderline” and 4 “Don't know” responses. The script selects code 2 directly. It does not use the derived codebook field `DIQ010_clean`. No separate pregnancy exclusion was applied.

Among the 4,517 eligible respondents, 57 lacked only BMI, 201 lacked only HbA1c and 265 lacked both. No values were imputed. The [selection flowchart](results/cohort_flowchart.png) shows the sequence, while the [missing data table](results/missing_data_summary.csv) reports variable-specific counts.

## Variables and model

- **Exposure.** BMI (`BMXBMI`, kg/m²) entered the model as a continuous variable. The coefficient represents a 1 kg/m² higher BMI.
- **Outcome.** Participants with 5.7% ≤ HbA1c (`LBXGH`) <6.5% were coded 1 (1,244 participants). Those below 5.7% were coded 0 (2,604 participants). This research definition uses a single measurement.
- **Adjustment.** Age in years (`RIDAGEYR`, top-coded at 80) entered as a continuous term. The model treated `RIAGENDR` as a factor. BMI and age were assumed to have linear associations with the log odds.

[validate_survey.R](validate_survey.R) creates a survey design from the Python export using two-year examination weights (`WTMEC2YR`), strata (`SDMVSTRA`) and primary sampling units (`SDMVPSU`) nested within strata. It then subsets the design to `in_analysis = 1` and fits a survey-weighted logistic regression with `survey::svyglm` and a quasibinomial family.

**Weight check.** The R script applies `WTMEC2YR > 0` before constructing the design. In the inspected export, 550 records had tiny positive weights below 1e-10, so they passed this filter. None belonged to the analytical sample. Check the original zero coding before interpreting the size of the full examination sample.

The adjusted prevalence odds ratio is the exponential of the BMI coefficient. The 95% confidence limits use the design-based standard error and the 97.5th percentile of the t distribution with the fitted model’s residual degrees of freedom, then exponentiate both limits. See the [model output](results/p1_adjusted_or.csv).

## Interpretation and limitations

The adjusted odds ratio was 1.064 (95% CI 1.049–1.079). At the same modeled age and sex, participants with a BMI 1 kg/m² higher had approximately 6.4% higher odds of meeting the study definition. This estimate describes odds, not a percentage-point difference in prevalence.

Complete-case selection may introduce bias. Self-reported diagnosis and a single HbA1c measurement may misclassify participants. The definition does not incorporate fasting glucose or oral glucose tolerance testing. Adjustment for age and sex leaves potential residual confounding.
