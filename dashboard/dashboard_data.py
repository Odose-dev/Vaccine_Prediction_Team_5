"""Aggregate figures transcribed from Team 5's saved notebook and result CSVs."""

HYPOTHESES = {
    "H1 · Demographics": {
        "Age group": [
            ("18–34", 19.0, 28.5), ("35–44", 19.8, 36.3),
            ("45–54", 19.5, 40.1), ("55–64", 24.3, 51.1), ("65+", 22.7, 67.4),
        ],
    },
    "H2 · Socioeconomic factors": {
        "Insurance status": [("Uninsured", 14.7, 22.9), ("Insured", 31.8, 53.8)],
        "Housing tenure": [("Own", 22.2, 50.1), ("Rent", 18.9, 37.1), ("Unknown", 19.4, 41.9)],
        "Income and poverty": [
            ("Below poverty", 19.1, 36.3), ("Above poverty, ≤ $75k", 20.3, 47.7),
            ("> $75k", 25.3, 49.7), ("Unknown", 18.9, 44.8),
        ],
    },
    "H3 · Doctor recommendations": {
        "H1N1 recommendation": [("No", 13.6, 42.3), ("Yes", 53.2, 66.2)],
        "Seasonal flu recommendation": [("No", 16.2, 34.6), ("Yes", 34.8, 73.8)],
    },
    "H4 · Knowledge and beliefs": {
        "H1N1 knowledge score": [("0", 14.4, 36.6), ("1", 18.2, 43.3), ("2", 27.8, 54.3)],
        "Belief in seasonal vaccine effectiveness": [
            ("1", 7.3, 15.8), ("2", 9.3, 14.6), ("3", 13.3, 28.0),
            ("4", 17.7, 37.7), ("5", 30.8, 70.5),
        ],
    },
    "H5 · Chronic conditions": {
        "Reported chronic condition": [("No", 18.9, 41.4), ("Yes", 27.5, 60.4)],
    },
}

MODEL_RESULTS = [
    ("Gradient Boosting", 0.8408132449693138, 0.8575883230395879),
    ("Logistic Regression", 0.8379131068525396, 0.8543527502439179),
    ("Random Forest", 0.8357507782812159, 0.8547997451537528),
]

FEATURE_IMPORTANCE = {
    "H1N1": [
        ("doctor_recc_h1n1", 0.098242), ("opinion_h1n1_vacc_effective", 0.046129),
        ("opinion_h1n1_risk", 0.032097), ("health_worker", 0.007233),
        ("opinion_seas_risk", 0.004324), ("age_group", 0.003543),
    ],
    "Seasonal flu": [
        ("opinion_seas_risk", 0.066908), ("doctor_recc_seasonal", 0.050018),
        ("age_group", 0.035886), ("opinion_seas_vacc_effective", 0.031442),
        ("health_worker", 0.005119), ("seasonal_vaccine_confidence_score", 0.003978),
    ],
}
