import pandas as pd
from predict import predict

# Load evaluation data
df = pd.read_csv("data/training.csv")

total = len(df)
correct_plan = 0
correct_lob = 0
both_correct = 0

for _, row in df.iterrows():
    result = predict(row["payer_input"], row["plan_input"])

    pred_plan = result["plan_type"]
    pred_lob = result["line_of_business"]

    true_plan = row["plan_type"]
    true_lob = row["line_of_business"]

    if pred_plan == true_plan:
        correct_plan += 1

    if pred_lob == true_lob:
        correct_lob += 1

    if pred_plan == true_plan and pred_lob == true_lob:
        both_correct += 1

print("\n📊 MODEL ACCURACY REPORT")
print("=" * 40)
print(f"Total samples           : {total}")
print(f"Plan Type Accuracy      : {correct_plan / total:.2%}")
print(f"Line of Business Accuracy: {correct_lob / total:.2%}")
print(f"Exact Match Accuracy    : {both_correct / total:.2%}")
