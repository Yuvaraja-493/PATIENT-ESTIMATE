import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.multioutput import MultiOutputClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

df = pd.read_csv("data/training.csv")

df["text"] = df["payer_input"].astype(str) + " " + df["plan_input"].astype(str)
X = df["text"]

label_cols = ["plan_type", "line_of_business"]

encoders = {}
Y = []

for col in label_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le
    Y.append(df[col])

Y = list(zip(*Y))

vectorizer = TfidfVectorizer(
    ngram_range=(1, 3),
    max_features=40000,
    min_df=2
)

X_vec = vectorizer.fit_transform(X)

model = MultiOutputClassifier(
    LogisticRegression(max_iter=2000)
)

model.fit(X_vec, Y)

pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))
pickle.dump(model, open("model/model.pkl", "wb"))
pickle.dump(encoders, open("model/encoders.pkl", "wb"))

print("✅ Model trained cleanly")
