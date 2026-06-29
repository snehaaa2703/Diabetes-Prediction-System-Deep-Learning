import os
import pickle
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping


# Load Dataset

dataset_path = os.path.join("dataset", "diabetes.csv")

df = pd.read_csv(dataset_path)

print("\nDataset Loaded Successfully\n")
print(df.head())


# Features & Target


X = df.drop("Outcome", axis=1)
y = df["Outcome"]


# Feature Scaling


scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# Save scaler

os.makedirs("trained_model", exist_ok=True)

with open("trained_model/scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)


# Train Test Split


X_train, X_test, y_train, y_test = train_test_split(
    X_scaled,
    y,
    test_size=0.20,
    random_state=42
)


# Deep Learning Model


model = Sequential()

model.add(Dense(32, activation="relu", input_shape=(8,)))
model.add(Dropout(0.2))

model.add(Dense(16, activation="relu"))
model.add(Dropout(0.2))

model.add(Dense(1, activation="sigmoid"))

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

early_stop = EarlyStopping(
    monitor="val_loss",
    patience=10,
    restore_best_weights=True
)


# Training


history = model.fit(
    X_train,
    y_train,
    validation_data=(X_test, y_test),
    epochs=100,
    batch_size=32,
    callbacks=[early_stop],
    verbose=1
)


# Evaluation

loss, accuracy = model.evaluate(X_test, y_test, verbose=0)

print("\nModel Accuracy:", round(accuracy * 100, 2), "%")


# Save Model


model.save("trained_model/diabetes_model.keras")

print("\nModel Saved Successfully!")
print("Scaler Saved Successfully!")