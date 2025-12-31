import pandas as pd
from predict import predict
from collections import Counter

df = pd.read_csv("data/training.csv")

plan_confusion = Counter()
lob_confusion = Counter()

for _, row in df.iterrows():
    pred = predict(row["payer_input"], row["plan_input"])

    plan_confusion[(row["plan_type"], pred["plan_type"])] += 1
    lob_confusion[(row["line_of_business"], pred["line_of_business"])] += 1

print("\n📊 PLAN TYPE CONFUSION")
for (true, pred), count in plan_confusion.items():
    print(f"True: {true:12s} → Pred: {pred:12s} : {count}")

print("\n📊 LINE OF BUSINESS CONFUSION")
for (true, pred), count in lob_confusion.items():
    print(f"True: {true:12s} → Pred: {pred:12s} : {count}")
