# 🏠 House Price Prediction Using Machine Learning

## Project Overview

The House Price Prediction project is a Machine Learning regression application developed to estimate median house values based on housing and geographical features.

The project uses the California Housing Dataset and applies data analysis, preprocessing, feature selection, and regression techniques to develop a predictive model.

An interactive web application is built with Streamlit, allowing users to enter housing information and receive estimated house values.

## 🎯 Project Objectives

- Explore and understand the California Housing Dataset.
- Perform data cleaning and preprocessing.
- Analyse relationships between housing features.
- Identify useful features for prediction.
- Develop a Linear Regression model.
- Compare regression models to assess their performance.
- Evaluate model performance using Mean Absolute Error (MAE) and R².
- Build and deploy an interactive Streamlit application.

## 📊 Dataset Description

**Dataset:** California Housing Dataset

**Source:** Scikit-learn

**Dataset documentation:**  
https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html

Dataset characteristics:

- Total records: 20,640
- Input features: 8
- Target variable: MedHouseVal

### Features

| Feature | Description |
|---|---|
| MedInc | Median income |
| HouseAge | Median house age |
| AveRooms | Average rooms |
| AveBedrms | Average bedrooms |
| Population | Population |
| AveOccup | Average household occupancy |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| MedHouseVal | Median house value (target) |

The target values are expressed in units of $100,000.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Jupyter Notebook
- Git and GitHub

## 🔬 Project Methodology

The project follows these stages:

### 1. Data Collection
The California Housing Dataset is retrieved using Scikit-learn's `fetch_california_housing()` function.

### 2. Exploratory Data Analysis
- Examine dataset dimensions.
- Identify missing values.
- Generate descriptive statistics.
- Visualize feature distributions.
- Analyse feature correlations.

### 3. Data Preprocessing
- Handle missing values where necessary.
- Select relevant features.
- Prepare input variables and target variable.
- Split data into training and testing sets.
- Apply feature scaling where appropriate.

### 4. Model Development
Linear Regression is used as the primary regression algorithm.

A second regression model is used for comparison to assess predictive performance.

### 5. Model Evaluation

The project uses:

- Mean Absolute Error (MAE)
- R-squared (R²)

An actual-versus-predicted plot is also used to examine model performance.

### 6. Model Deployment

The trained model is saved and integrated into a Streamlit web application.

Users can provide housing features and obtain a predicted median house value.

## 🌐 Web Application Features

- Interactive user input fields.
- House value prediction.
- Automated prediction results.
- Simple and user-friendly interface.
- Streamlit web deployment.

## 📁 Project Structure

```text
house-price-prediction/
│
├── house_price_prediction.ipynb
├── house_price_streamlit_app.py
├── requirements.txt
├── README.md
│
└── models/
    └── house_price_model.pkl
```

*Adjust the model filename and folder structure to match the files in your actual repository.*

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project directory

```bash
cd house-price-prediction
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Streamlit application

```bash
python -m streamlit run house_price_streamlit_app.py
```

The application will normally be available at:

```text
http://localhost:8501
```

## 📈 Model Performance

The model is evaluated using MAE and R².

| Evaluation Metric | Result |
|---|---|
| Mean Absolute Error (MAE) | To be updated |
| R² Score | To be updated |

Actual model evaluation results should be inserted after training and testing.

## ⚠️ Limitations

- The model is based on California housing data.
- Predictions represent median house values for geographical housing groups, not professional valuations of individual properties.
- Model performance depends on data quality and the selected features.
- Predictions should not be treated as guaranteed market prices.

## 🚀 Future Improvements

- Experiment with additional regression algorithms.
- Improve feature selection and model performance.
- Enhance the Streamlit dashboard.
- Add more interactive visualizations.
- Explore additional housing datasets.

## 👨‍💻 Author

**UGWU CHISOM**

Aspiring AI and Machine Learning Engineer

GitHub: https://github.com/ugwu-chisom

## Acknowledgements

This project was developed as part of the AI and Machine Learning Capstone Project for the Tech4Youth Advanced ICT Skills Training Programme, One Hope TechHub.

