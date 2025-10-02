from .state import CreditState
from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "synthetic_credit_data.csv"
def consent_node(state: CreditState) -> CreditState:
    state.consent_status = "granted"
    state.audit_log.append({"step": "consent", "ok": True})
    return state

def ingest_node(state: CreditState) -> CreditState:
    df = pd.read_csv(DATA_PATH)
    row = df.loc[df["user_id"] == state.user_id]
    if row.empty:
        # Fallback: pick a random user if your ID isn't in the dataset
        row = df.sample(1)
    r = row.iloc[0].to_dict()

    # Populate inputs and features from dataset
    state.inputs["credit_file"] = {
        "inq_12m": int(r["inquiries_12m"]),
        "util": float(r["utilization"]),
        "delinq_90d": int(r["delinq_90d"])
    }
    state.inputs["txns"] = [{"amt": -float(r["monthly_expense"]), "mcc": "5411"}]

    state.features.update({
        "monthly_income": float(r["monthly_income"]),
        "monthly_expense": float(r["monthly_expense"]),
        "utilization": float(r["utilization"])
    })
    state.audit_log.append({"step": "ingest", "source": "csv"})
    return state

def fe_node(state: CreditState) -> CreditState:
    income = state.features.get("monthly_income", 5000.0)
    expense = state.features.get("monthly_expense", 3000.0)
    dti = expense / income if income > 0 else 1.0
    state.features["dti"] = dti
    state.audit_log.append({"step": "features"})
    return state


def risk_node(state: CreditState) -> CreditState:
    util = state.features.get("utilization", 0.3)
    income = state.features.get("monthly_income", 5000)
    expense = state.features.get("monthly_expense", 3000)
    dti = expense / income if income > 0 else 1
    pd = min(0.01 + util*0.2 + dti*0.3, 0.99)
    fraud = 0.02
    state.risk_scores = {"pd": pd, "fraud": fraud}
    state.audit_log.append({"step": "risk", "pd": pd, "fraud": fraud})
    return state

def policy_node(state: CreditState) -> CreditState:
    pd = state.risk_scores["pd"]
    fraud = state.risk_scores["fraud"]
    if pd < 0.08 and fraud < 0.05:
        state.decision = "approve"
        state.policy_citations = ["POL-CR-105(1)"]
    elif pd > 0.20 or state.inputs["credit_file"]["delinq_90d"] == 1:
        state.decision = "deny"
        state.policy_citations = ["POL-CR-105(3)"]
    else:
        state.decision = "review"
        state.policy_citations = ["SYW-EXCEPT-9"]
    state.audit_log.append({"step": "policy", "decision": state.decision})
    return state

def offer_node(state: CreditState) -> CreditState:
    if state.decision == "approve":
        state.offer = {"credit_step_up_pct": 10, "bonus_multiplier": "x3_groceries"}
    state.rationale = f"Decision {state.decision} with PD={state.risk_scores['pd']:.2%}"
    state.audit_log.append({"step": "offer", "offer": state.offer})
    return state
