
import pandas as pd
import joblib

# Load trained ML pipeline
ml_model = joblib.load("./models/car_price_model.pkl")

print("\n===== USED CAR PRICE PREDICTOR =====\n")

# Collect user input
car_year = int(input("Manufacturing Year: "))
engine_size = float(input("Engine Size: "))
mileage = float(input("Mileage: "))

fuel_type = input("Fuel Type: ")
transmission = input("Transmission: ")
condition = input("Condition: ")
brand = input("Brand: ")
car_model = input("Car Model: ")

# Create input DataFrame
car = pd.DataFrame([{
    "Brand": brand,
    "Year": car_year,
    "Engine Size": engine_size,
    "Fuel Type": fuel_type,
    "Transmission": transmission,
    "Mileage": mileage,
    "Condition": condition,
    "Model": car_model
}])

# Predict price
predicted_price = ml_model.predict(car)[0]

print("\n==============================")
print(f"Predicted Car Price: {predicted_price:,.2f}")
print("==============================")
