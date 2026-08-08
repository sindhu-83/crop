import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# load dataset
data = pd.read_csv("dataset.csv")

X = data[["rainfall","temperature","area"]]
y = data["yield"]

model = LinearRegression()
model.fit(X,y)

joblib.dump(model,"model.pkl")

print("Model trained and saved")