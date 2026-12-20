# Data dictionary — NHANES 2017–2018

| Variable | File | Type / unit | Meaning and coding |
|---|---|---|---|
| SEQN | DEMO_J; BMX_J; GHB_J; DIQ_J | Numeric ID | Respondent sequence number; join key within cycle |
| RIDAGEYR | DEMO_J | Years | Age at screening; 80 represents age 80 or older |
| RIAGENDR | DEMO_J | Categorical | 1 = male, 2 = female |
| WTMEC2YR | DEMO_J | Weight | Two-year MEC examination sample weight |
| SDMVSTRA | DEMO_J | Design variable | Masked variance pseudo-stratum |
| SDMVPSU | DEMO_J | Design variable | Masked variance pseudo-PSU |
| BMXBMI | BMX_J | kg/m² | Body mass index from examination |
| LBXGH | GHB_J | % | Glycohemoglobin (HbA1c) |
| DIQ010 | DIQ_J | Categorical | Doctor told you have diabetes; 1 = yes, 2 = no, 3 = borderline, 7 = refused, 9 = don't know |

Check the linked CDC codebooks in README.md for eligibility and missing-value codes. Inspect missingness before defining the analytic sample. Derived outcome: HbA1c-defined prediabetes = 5.7–6.4%, among eligible participants after exclusions.
