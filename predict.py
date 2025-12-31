import pickle
from rules import normalize_payer, normalize_clean_plan, rule_engine

# Load model artifacts
vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))
model = pickle.load(open("model/model.pkl", "rb"))
encoders = pickle.load(open("model/encoders.pkl", "rb"))


def predict(payer_name: str, plan_name: str):
    clean_payer = normalize_payer(payer_name)
    clean_plan = normalize_clean_plan(plan_name, clean_payer)

    # ============================
    # 1️⃣ RULE ENGINE FIRST
    # ============================
    rule_result = rule_engine(plan_name)
    if rule_result:
        return {
            "clean_payer": clean_payer,
            "clean_plan": clean_plan,
            "plan_type": rule_result["plan_type"],
            "line_of_business": rule_result["lob"],
            "classification_source": rule_result["source"],
            "explain_reason": rule_result["reason"],
            "confidence": 1.0
        }

    # ============================
    # 2️⃣ ML FALLBACK
    # ============================
    text = payer_name + " " + plan_name
    X = vectorizer.transform([text])

    probs = model.predict_proba(X)
    preds = model.predict(X)[0]

    result = {}
    confidence = {}

    for i, col in enumerate(encoders):
        class_probs = probs[i][0]
        confidence[col] = round(float(max(class_probs)), 3)
        result[col] = encoders[col].inverse_transform([preds[i]])[0]

    # ============================
    # 🔒 SAFETY GUARDS
    # ============================

    # ❌ Block hallucinated D-SNP
    if result["plan_type"] == "HMO D-SNP" and "D-SNP" not in plan_name.upper():
        result["plan_type"] = "Other"

    # ❌ Confidence-based fallback
    if confidence.get("plan_type", 0) < 0.60:
        result["plan_type"] = "Other"

    if confidence.get("line_of_business", 0) < 0.60:
        result["line_of_business"] = "Commercial"

    return {
        "clean_payer": clean_payer,
        "clean_plan": clean_plan,
        "plan_type": result["plan_type"],
        "line_of_business": result["line_of_business"],
        "classification_source": "ml",
        "explain_reason": "ml_prediction",
        "confidence": confidence
    }
