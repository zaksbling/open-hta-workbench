import json
from dataclasses import asdict

import streamlit as st

from model import compare, run_model

EVIDENCE = {
    "id": "SYN-001",
    "source": "Fictional Study A, Table 2, treatment arm",
    "parameter": "Annual progression probability",
    "value": 0.12,
    "unit": "probability per annual cycle",
}
ASSUMPTIONS = {
    "comparator_progression": 0.22,
    "comparator_annual_price": 0.0,
    "base_case_annual_price": 3_000.0,
    "years": 10,
    "discount": 0.035,
}

st.set_page_config(page_title="OpenHTA Workbench")
st.title("OpenHTA Workbench")
st.caption("Synthetic demonstration — not a reimbursement forecast.")
st.header("1. Review the evidence input")
st.json(EVIDENCE)
if not st.checkbox("Approve this synthetic progression input for the model"):
    st.info("Approve the evidence input before running the model.")
    st.stop()

st.header("2. Run a price scenario")
scenario_price = st.number_input("Scenario annual acquisition price (£)", min_value=0, value=2_500, step=250)
threshold = st.number_input("Illustrative willingness-to-pay threshold (£ per QALY)", min_value=0, value=25_000, step=1_000)
settings = {key: ASSUMPTIONS[key] for key in ("years", "discount")}
comparator = run_model(ASSUMPTIONS["comparator_progression"], ASSUMPTIONS["comparator_annual_price"], **settings)
results = {}
rows = []
for label, price in {"Base case": ASSUMPTIONS["base_case_annual_price"], "Price scenario": scenario_price}.items():
    treatment = run_model(EVIDENCE["value"], price, **settings)
    result = compare(treatment, comparator, threshold)
    results[label] = {"annual_price": price, "treatment": asdict(treatment), "comparison": result}
    icer = result["icer"]
    rows.append({
        "Case": label,
        "Annual price": f"£{price:,.0f}",
        "Incremental cost": f"£{result['incremental_cost']:,.0f}",
        "Incremental QALYs": f"{result['incremental_qalys']:.3f}",
        "ICER": "—" if icer is None else f"£{icer:,.0f} per QALY",
        "Incremental net monetary benefit": f"£{result['incremental_net_monetary_benefit']:,.0f}",
    })
st.table(rows)
st.caption("Net monetary benefit values the QALY gain at the selected threshold and subtracts incremental cost. It is not a reimbursement prediction.")

st.header("3. Export the comparison")
report = {
    "model_id": "synthetic-cohort-v0.1",
    "synthetic_demo": True,
    "evidence": {**EVIDENCE, "approved_for_this_run": True},
    "assumptions": ASSUMPTIONS,
    "threshold_gbp_per_qaly": threshold,
    "comparator": asdict(comparator),
    "results": results,
}
st.download_button("Download scenario report", data=json.dumps(report, indent=2), file_name="openhta-scenario.json", mime="application/json")
