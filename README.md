# Flu Shot Learning — Team 5

This ReDI School Data Circle project uses historical survey responses to predict whether respondents received the H1N1 vaccine and whether they received the seasonal flu vaccine. The models estimate one probability per target.

[ReDI School assignment](https://github.com/ReDI-School/data-circle/tree/main/projects/flu_shot) · [DrivenData competition and data](https://www.drivendata.org/competitions/66/flu-shot-learning/)

## Project results

Gradient Boosting led the recorded validation comparison for both targets, with ROC AUC of **0.841 for H1N1** and **0.858 for seasonal flu**. The unweighted mean was **0.849**. The scores come from the team's validation results.

Seasonal flu uptake rose across age groups. Reported doctor recommendation was associated with substantially higher uptake of both vaccines. The [final report](documentation/final_report.md) covers all five hypotheses, evaluation and limitations.

## Repository layout

| Path | Contents |
|---|---|
| `data_sets/` | Input data |
| `notebook/` | EDA, feature engineering and model development notebooks |
| `documentation/` | Hypotheses, cleaning decisions and final findings |
| `storage/` | Cleaned and engineered data, plus intermediate outputs |
| `models/` | Saved H1N1 and seasonal pipelines |
| `results/` | Validation comparisons, tuning and feature importance |

## Review and rerun

From the repository root, create a Python environment and install the project dependencies.

```bash
python -m venv .venv
```

On Windows PowerShell, activate it with `.venv\Scripts\Activate.ps1`. On macOS or Linux, use `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m pip install jupyterlab
python -m jupyter lab
```

1. Check the first data-loading cell in each notebook for its expected working directory and paths. If the inputs are absent, get the corresponding files from DrivenData and place them at the locations expected by the notebooks.
2. Start with `notebook/01_new_EDA.ipynb` to review vaccination rates, cleaning and hypothesis analysis.
3. Review `notebook/02_new_feature_engineering.ipynb` and `notebook/02_sprint_2_complete.ipynb` for feature engineering and model development. Check their expected intermediate inputs before executing cells that generate files.
4. Compare the resulting metrics with `results/validation_model_comparison.csv`. Review the cross-validation and hyperparameter tuning CSVs for additional experiment results.

A clean-checkout run is still pending. The committed notebook outputs and CSVs provide the figures reported here.

## Project documents

- [Research hypotheses](documentation/hypothesis.md)
- [Final report](documentation/final_report.md)
- [Cleaning decisions](documentation/cleaning_decisions.md)
