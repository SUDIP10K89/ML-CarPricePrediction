#This project was built by Sudip Shrestha and Riwaj Pudasaini

# 🚗 Used Car Price Prediction

A Machine Learning project that predicts the selling price of used cars based on their specifications and characteristics. Built using Python, Pandas, NumPy, and Scikit-learn.

## 📌 Project Overview

The goal of this project is to develop a regression-based machine learning model that estimates the price of a used car based on features such as brand, manufacturing year, engine size, fuel type, transmission, mileage, condition, and model.

The project covers the fundamental stages of a machine learning workflow, from data exploration and preprocessing to model training, evaluation, and prediction.

## ✨ Features

- Data loading and exploration using Pandas.
- Exploratory Data Analysis (EDA).
- Missing value handling using imputation.
- Categorical feature encoding using One-Hot Encoding.
- Numerical feature scaling using StandardScaler.
- Multiple regression algorithms.
- Model evaluation using regression metrics.
- Saving and loading trained models using Joblib.
- Command-line interface for predicting car prices.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model serialization |

## 📂 Project Structure

```text
used-car-price-predictor/
│
├── data/
│   └── raw/
│       └── cars.csv
│
├── notebooks/
│   └── exploration.ipynb
│
├── models/
│   └── car_price_model.pkl
│
├── predict.py
├── requirements.txt
└── README.md
```

## 📊 Dataset Information

The dataset contains the following columns:

| Feature | Description |
|---|---|
| Car ID | Unique car identifier |
| Brand | Manufacturer of the car |
| Year | Manufacturing year |
| Engine Size | Engine displacement |
| Fuel Type | Type of fuel used |
| Transmission | Transmission type |
| Mileage | Distance travelled |
| Condition | Overall car condition |
| Price | Selling price (target variable) |
| Model | Car model name |

**Target Variable:** `Price`

**Input Features:** Brand, Year, Engine Size, Fuel Type, Transmission, Mileage, Condition, and Model.

`Car ID` is excluded from model training.

## ⚙️ Machine Learning Workflow

1. **Data Collection:** Load the used car dataset.
2. **Exploratory Data Analysis:** Examine distributions, correlations, and missing values.
3. **Data Preprocessing:** Handle missing values, encode categorical variables, and scale numerical features.
4. **Data Splitting:** Divide the dataset into training and testing sets.
5. **Model Training:** Train regression algorithms.
6. **Model Evaluation:** Compare model performance using regression metrics.
7. **Model Saving:** Save the trained preprocessing and prediction pipeline using Joblib.
8. **Prediction:** Accept car specifications through a command-line interface and predict the selling price.

## 🤖 Machine Learning Algorithms

The project explores the following regression algorithms:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

The models are compared to evaluate their prediction performance.

## 📈 Evaluation Metrics

The following metrics are used:

- **Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted prices.
- **Mean Squared Error (MSE):** Measures the average squared prediction error.
- **Root Mean Squared Error (RMSE):** Measures prediction error in the original target units.
- **R² Score:** Measures how much variation in the target variable is explained by the model.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd used-car-price-predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Train and save the model

Run the Jupyter Notebook:

```bash
jupyter notebook
```

Execute the notebook cells to preprocess the dataset, train the selected model, and save the trained pipeline inside the `models/` directory.

### 6. Run the prediction application

```bash
python predict.py
```

Enter the requested car specifications to receive a predicted selling price.

## 🔮 Future Improvements

- Develop a web interface using Streamlit.
- Improve prediction accuracy through hyperparameter tuning.
- Explore additional regression algorithms.
- Add interactive data visualizations.
- Deploy the model as a web application.
- Develop a REST API for model predictions.

## 👨‍💻 Author

**Sudip Shrestha**

Engineering Student | Python & Machine Learning Enthusiast

---

*This project was developed as a practical exploration of machine learning concepts and regression-based price prediction.*