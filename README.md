# NHANES Prediabetes — Project 1

## Research question
Among US adults aged 20 or older without self-reported diagnosed diabetes, how is BMI associated with HbA1c-defined prediabetes in NHANES 2017–2018?

This cross-sectional analysis uses NHANES 2017–2018 data. [Read the full methods and limitations](METHODS.md).

## Data
Download the 2017–2018 XPT files from CDC and place them in `data/raw/` locally.

- [DEMO_J — demographics and survey design](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DEMO_J.htm)
- [BMX_J — body measures](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/BMX_J.htm)
- [GHB_J — glycohemoglobin](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/GHB_J.htm)
- [DIQ_J — diabetes questionnaire](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/DIQ_J.htm)

Join participant-level files on SEQN within the same cycle. Check uniqueness and missing values before and after joining.

## Methods

We included adults aged 20 or older who answered “No” to the diabetes diagnosis question, had measured BMI and HbA1c, and had HbA1c below 6.5%. We compared participants with HbA1c of 5.7% to below 6.5% with those below 5.7%.

We used survey-weighted logistic regression to estimate the prevalence odds ratio per 1 kg/m² higher BMI, adjusting for age and sex. The [methods note](METHODS.md) details the exclusions, survey design and confidence interval calculation.

## Repository
- `data_dictionary.md` describes candidate variables and coding.
- `literature_review.md` records five relevant studies and their relevance.
- `data/raw/` is for local downloads and excluded from version control.

- [METHODS.md](METHODS.md) documents the analysis implemented in Python and R.

## Participant Selection

A total of 9,254 participants were initially included from
NHANES 2017–2018. After applying the eligibility criteria
and excluding participants with missing BMI or HbA1c
measurements, the final analytical sample consisted of
3,848 adults.

The participant selection process is illustrated below.

![Participant Selection Flowchart](results/cohort_flowchart.png)

## Missing Data Assessment

Among 4,517 adults without a self-reported diabetes diagnosis:

- 322 participants (7.13%) had missing BMI measurements.
- 466 participants (10.32%) had missing HbA1c measurements.
- 265 participants (5.87%) had both measurements missing.

A total of 523 participants (11.58%) were excluded due to
missing BMI or HbA1c data, leaving 3,994 participants with
complete measurements before applying the HbA1c exclusion criterion.

A complete-case analysis was performed. Potential selection bias
associated with missing data should be considered when
interpreting the findings.

[View the missing data summary](results/missing_data_summary.csv)

## Preliminary results

After adjustment for age and sex, each 1 kg/m² increase
in BMI was associated with 6.4% higher odds of
HbA1c-defined prediabetes.

- Adjusted OR: 1.064
- 95% CI: 1.049–1.079
- Analytical sample: 3,848 participants
- Survey weight: WTMEC2YR
- Survey design: SDMVSTRA and SDMVPSU

The R survey and Python calculations agreed to
three decimal places.

This cross-sectional association does not establish
causality. Complete-case selection may introduce bias.

## Reproduce the analysis

Requirements
- Python with pandas
- R with the survey package

Run from the project directory

```bash
python prepare_data.py
```

Then run `validate_survey.R` in R.

The result is saved to `results/p1_adjusted_or.csv`.

## NHANES Codebook

The codebook summarizes 10 variables from the NHANES
2017–2018 cycle, including their descriptions, statistical
types, data types, missing values and observed ranges.

Missing percentages are calculated separately for each
source dataset before merging.

Special response codes (7 = Refused, 9 = Don't know)
were recoded as missing in DIQ010_clean.

[View the NHANES codebook](results/nhanes_codebook.csv)

## AI Usage Statement

This project is part of my training in clinical data science and epidemiology.
I used generative AI tools to help write and debug code, create visualizations,
and draft documentation. I also used them to explore methodological questions,
including how to define the study population and interpret missing data.
