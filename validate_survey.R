library(survey)

data <- read.csv("data/raw/nhanes_p1_survey.csv")

design <- svydesign(
    ids = ~SDMVPSU,
    strata = ~SDMVSTRA,
    weights = ~WTMEC2YR,
    nest = TRUE,
    data = subset(data, WTMEC2YR > 0)
)

analysis_design <- subset(design, in_analysis == 1)

fit <- svyglm(
    prediabetes ~ BMXBMI + RIDAGEYR + factor(RIAGENDR),
    design = analysis_design,
    family = quasibinomial()
)

beta <- unname(coef(fit)["BMXBMI"])
se <- sqrt(vcov(fit)["BMXBMI", "BMXBMI"])
critical <- qt(0.975, df = fit$df.residual)

results <- data.frame(
    OR = exp(beta),
    CI_lower = exp(beta - critical * se),
    CI_upper = exp(beta + critical * se)
)

print(results)
write.csv(results, "results/p1_adjusted_or.csv", row.names = FALSE)