import pandas as pd
import pickle

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

data = pd.read_csv("gender_dataset.csv")

X = data["name"]
y = data["gender"]

vectorizer = CountVectorizer(analyzer='char')
X_vector = vectorizer.fit_transform(X)

model = MultinomialNB()
model.fit(X_vector, y)

with open("gender_model.pkl", "wb") as file:
    pickle.dump((model, vectorizer), file)

print("Model trained and saved successfully!")