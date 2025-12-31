import pickle
from rules import normalize_payer, normalize_clean_plan, rule_engine

vectorizer = pickle.load(open("model/vectorizer.pkl", "rb"))
model = pickle.load(open("model/model.pkl", "rb"))
encoders = pickle.load(open("model/encoders.pkl", "rb"))

def predict(payer_name: str, plan_name: str):
    clean_payer = normalize_payer(payer_name)
    clean_plan = normalize_clean_plan(plan_name, clean_payer)

    text = payer_name + " " + plan_name
    X = vectorizer.transform([text])
    preds = model.predict(X)[0]

    result = {}

    for i, col in enumerate(encoders):
        result[col] = encoders[col].inverse_transform([preds[i]])[0]

    rule_plan, rule_lob = rule_engine(plan_name)

    if rule_plan:
        result["plan_type"] = rule_plan
    if rule_lob:
        result["line_of_business"] = rule_lob

    result["clean_payer"] = clean_payer
    result["clean_plan"] = clean_plan

    return result
