# Flu Shot Learning — Team 5 final report

## Objective and data

We estimated two probabilities for each respondent, one for H1N1 vaccine uptake and one for seasonal flu vaccine uptake. We also examined which responses and respondent characteristics were associated with uptake. The project uses historical National 2009 H1N1 Flu Survey data. The EDA notebook lists 26,707 records in the training data.

## Exploratory analysis

Each figure below is the percentage vaccinated **within the indicated group**, based on the saved notebook output. A percentage-point gap subtracts one group rate from the other. The examples describe observed associations. Group counts, uncertainty intervals and adjusted effect estimates were outside the scope of these reported comparisons.

### H1. Demographics

| Age group | H1N1 uptake | Seasonal uptake |
|---|---:|---:|
| 18–34 | 19.0% | 28.5% |
| 35–44 | 19.8% | 36.3% |
| 45–54 | 19.5% | 40.1% |
| 55–64 | 24.3% | 51.1% |
| 65+ | 22.7% | 67.4% |

Seasonal uptake rose across the age groups, with a 38.9-point gap between the youngest and oldest groups. The H1N1 range was 5.3 points, with the highest rate in the 55–64 group. The saved model results also show higher reported importance for age in the seasonal model than in the H1N1 model. These results support the age portion of H1 descriptively.

### H2. Socioeconomic factors

| Comparison | H1N1 uptake | Seasonal uptake |
|---|---:|---:|
| Reported insured vs. uninsured | 31.8% vs. 14.7% | 53.8% vs. 22.9% |
| Homeowners vs. renters | 22.2% vs. 18.9% | 50.1% vs. 37.1% |
| Income above $75,000 vs. below poverty | 25.3% vs. 19.1% | 49.7% vs. 36.3% |

The selected comparisons show higher uptake among insured respondents, homeowners and the higher-income group. Insurance status had the widest gap among these examples. Differences in response availability and respondent characteristics could account for part of the observed gaps.

### H3. Doctor recommendations

| Matching vaccine and recommendation | Without recommendation | With recommendation | Gap |
|---|---:|---:|---:|
| H1N1 | 13.6% | 53.2% | 39.6 percentage points |
| Seasonal flu | 34.6% | 73.8% | 39.2 percentage points |

Reported uptake was substantially higher among respondents who reported receiving the corresponding recommendation. This comparison does not isolate the effect of a recommendation from factors such as access to care and eligibility.

### H4. Knowledge, beliefs and behaviour

Across recorded H1N1 knowledge scores of 0, 1 and 2, H1N1 uptake rose from 14.4% to 18.2% to 27.8%. Seasonal uptake across those groups rose from 36.6% to 43.3% to 54.3%. For opinions about seasonal vaccine effectiveness, respondents at scores 1 and 5 reported seasonal uptake of 15.8% and 70.5%, respectively. These examples support the knowledge and beliefs portions of H4 descriptively. Individual preventive behaviours would need their own comparisons before drawing conclusions about them.

### H5. Chronic conditions

Respondents reporting a chronic condition had higher uptake for both vaccines. H1N1 uptake was 27.5% versus 18.9%, a gap of 8.6 points. Seasonal uptake was 60.4% versus 41.4%, a gap of 19.0 points. Age and care access are examples of factors that could contribute to these differences.

## Model development and evaluation

The repository includes feature-engineering notebooks, cross-validation results, tuning results and saved pipelines for both targets. The table shows the recorded validation ROC AUC, rounded to three decimals. ROC AUC measures how well the model ranks vaccinated respondents above unvaccinated respondents across decision thresholds.

| Model | H1N1 | Seasonal flu | Mean across targets |
|---|---:|---:|---:|
| Gradient Boosting | 0.841 | 0.858 | 0.849 |
| Logistic Regression | 0.838 | 0.854 | 0.846 |
| Random Forest | 0.836 | 0.855 | 0.845 |

Means use the unrounded scores. Gradient Boosting recorded the highest AUC for both targets. The comparison uses saved validation results. No fresh training run or competition leaderboard score is reported here.

## Interpretation and limitations

- The survey covers a historical period. Uptake patterns may differ in other populations, places or seasons.
- Vaccine receipt, knowledge and recommendations are reported survey responses. Missingness and reporting error can affect comparisons.
- Unadjusted group differences may reflect overlapping factors. Predictive feature importance measures a feature's contribution to prediction in a model. It does not estimate a causal effect.
- The reported AUC addresses ranking performance. Assess calibration and subgroup performance separately before any operational use.

## Conclusion

The team produced separate models for H1N1 and seasonal flu uptake. The clearest documented examples were the age gradient for seasonal vaccination and the recommendation gap for both vaccines. Together, the EDA and model comparison explain where uptake varied in this historical sample and how well the trained models ranked the outcomes in validation.

## Sources

- [Team 5 EDA notebook](../notebook/01_new_EDA.ipynb)
- [Validation model comparison](../results/validation_model_comparison.csv)
- [H1N1 feature importance](../results/h1n1_feature_importance.csv)
- [Seasonal feature importance](../results/seasonal_feature_importance.csv)
- [ReDI Sprint 3 brief](https://github.com/ReDI-School/data-circle/blob/main/projects/flu_shot/sprint_3.md)
