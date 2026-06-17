import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import joblib

print("Loading dataset...")
df = pd.read_csv("Rice_Prediction/rice_prediction_output.csv")

# Extract Features and Target variables
X = df.drop(columns=['rice_output_kg', 'Predicted_Output'], errors='ignore')
y = df['rice_output_kg']

print("Splitting dataset into train and test sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training Random Forest Regressor (this may take a few moments)...")
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

print("Evaluating model...")
predictions = model.predict(X_test)
mse = mean_squared_error(y_test, predictions)
r2 = r2_score(y_test, predictions)
print(f"Mean Squared Error: {mse:.4f}")
print(f"R-squared Score: {r2:.4f}")

print("Saving model to model.pkl...")
joblib.dump(model, "model.pkl")
print("Model created successfully! You can now run the Streamlit dashboard.")
