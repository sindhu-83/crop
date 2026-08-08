import pandas as pd
import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import joblib

data = {
    "Rainfall": [100, 200, 150, 300, 250, 180],
    "Temperature": [25, 30, 28, 35, 32, 27],
    "Area": [10, 20, 15, 25, 18, 12],
    "Yield": [2, 4, 3, 5, 4.5, 2.5]
}

df = pd.DataFrame(data)

X = df.drop("Yield", axis=1)
y = df["Yield"]

scaler = StandardScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = tf.keras.Sequential([
    tf.keras.layers.Dense(64, activation='relu', input_shape=(3,)),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(1)
])

model.compile(optimizer='adam', loss='mse', metrics=['mae'])

model.fit(X_train, y_train, epochs=100)

model.save("crop_model.h5")
joblib.dump(scaler, "scaler.pkl")

print("Deep Learning model trained and saved!")