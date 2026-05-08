# Salary Prediction App

A simple Machine Learning web application built using Streamlit that predicts employee salary based on user input features.

---

## About

This project demonstrates a basic end-to-end ML workflow:

* Data preprocessing
* Feature encoding
* Model training using Linear Regression
* Real-time prediction through a web interface

---

## Features

* Predict salary based on:

  * Age
  * Experience
  * City Tier
  * Education
  * Department
* Simple and interactive UI using Streamlit
* Fast predictions

---

## Tech Stack

* Python
* Pandas
* Scikit-learn
* Streamlit

---

## Project Structure

salary-prediction-app/
│── app.py
│── salary_prediction_dataset.csv
│── requirements.txt
│── README.md

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/krishnaojha1670-stack/salary-prediction-app.git
```

### 2. Navigate to the project folder

```bash
cd salary-prediction-app
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

---

## How It Works

1. Dataset is loaded using Pandas
2. Categorical features are encoded using one-hot encoding
3. Linear Regression model is trained
4. User inputs are collected via Streamlit UI
5. Model predicts salary based on the inputs

---

## Future Improvements

* Model saving using joblib
* Better UI/UX
* Deployment on cloud (Streamlit Cloud / Render)
* Use advanced ML models

---

## Author

Krishna Ojha
Aspiring Data Scientist

LinkedIn: https://www.linkedin.com/in/krishna-ojha-59101a3a2

---

## License

This project is for learning purposes.
