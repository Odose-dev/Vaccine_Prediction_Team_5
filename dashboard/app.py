import pandas as pd
import streamlit as st

from dashboard_data import FEATURE_IMPORTANCE, HYPOTHESES, MODEL_RESULTS

REPO = "https://github.com/Odose-dev/Vaccine_Prediction_Team_5"
TARGETS = ["H1N1", "Seasonal flu"]

st.set_page_config(page_title="Flu Shot Learning | Team 5", page_icon="📊", layout="wide")
st.title("Flu Shot Learning")
st.caption("ReDI School Data Circle · Team 5 · Historical survey and validation results")

uptake, models, features = st.tabs(["Vaccination patterns", "Model comparison", "Feature importance"])

with uptake:
    left, right = st.columns(2)
    hypothesis = left.selectbox("Research hypothesis", list(HYPOTHESES))
    comparison = right.selectbox("Compare by", list(HYPOTHESES[hypothesis]))
    rates = pd.DataFrame(HYPOTHESES[hypothesis][comparison], columns=["Group", *TARGETS])
    st.subheader(comparison)
    st.bar_chart(rates, x="Group", y=TARGETS, y_label="Vaccinated within group (%)",
                 color=["#236f8e", "#d7882a"], stack=False, sort=False)
    st.dataframe(
        rates, hide_index=True,
        column_config={target: st.column_config.NumberColumn(format="%.1f%%") for target in TARGETS},
    )
    st.caption("Each percentage uses its own group as the denominator. The comparisons are descriptive.")
    st.markdown(f"[EDA notebook]({REPO}/blob/main/notebook/01_new_EDA.ipynb)")

with models:
    scores = pd.DataFrame(MODEL_RESULTS, columns=["Model", *TARGETS])
    scores["Mean ROC AUC"] = scores[TARGETS].mean(axis=1)
    best = scores.loc[scores["Mean ROC AUC"].idxmax()]
    st.subheader(f"{best['Model']} led the recorded validation comparison")
    for column, metric in zip(st.columns(3), [*TARGETS, "Mean ROC AUC"]):
        column.metric(metric, f"{best[metric]:.3f}")
    st.dataframe(
        scores, hide_index=True,
        column_config={
            metric: st.column_config.NumberColumn(format="%.3f")
            for metric in [*TARGETS, "Mean ROC AUC"]
        },
    )
    st.caption("ROC AUC measures ranking across thresholds. The mean weights both vaccine targets equally.")
    st.markdown(f"[Validation results]({REPO}/blob/main/results/validation_model_comparison.csv)")

with features:
    vaccine = st.radio("Vaccine", TARGETS, horizontal=True)
    ranking = pd.DataFrame(FEATURE_IMPORTANCE[vaccine], columns=["Feature", "Importance"])
    st.subheader(f"Six highest-ranked features for {vaccine}")
    st.bar_chart(ranking, x="Feature", y="Importance", horizontal=True, sort=False, color="#236f8e")
    st.dataframe(
        ranking, hide_index=True,
        column_config={"Importance": st.column_config.NumberColumn(format="%.6f")},
    )
    st.caption("Feature importance reflects what the model relied on for prediction. It does not estimate a causal effect.")
    result_prefix = "h1n1" if vaccine == "H1N1" else "seasonal"
    st.markdown(f"[Feature-importance results]({REPO}/blob/main/results/{result_prefix}_feature_importance.csv)")
