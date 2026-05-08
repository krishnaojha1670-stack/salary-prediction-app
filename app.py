import streamlit as st
import pandas as pd 
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("salary_prediction_dataset.csv")

# Convert categorical columns
data = pd.get_dummies(data, drop_first=True)

# Features and target
X = data.drop("Salary_INR", axis=1)
y = data["Salary_INR"]

# Train model
model = LinearRegression()
model.fit(X, y)

st.title("💼 Salary Prediction App")

st.write("Enter employee details")

age = st.number_input("Age", 18, 60)
experience = st.number_input("Experience (Years)", 0, 30)
city = st.selectbox("City Tier", [1, 2, 3])

education = st.selectbox("Education", ["B.Tech", "B.Sc", "MBA"])
department = st.selectbox("Department", ["IT", "Marketing", "Management", "Operations"])

if st.button("Predict Salary"):

    
    new_person = pd.DataFrame(0, index=[0], columns=X.columns)

    new_person["Age"] = age
    new_person["Experience_Years"] = experience
    new_person["City_Tier"] = city

    # Education encoding
    if education == "B.Tech":
        if "Education_B.Tech" in new_person.columns:
            new_person["Education_B.Tech"] = 1
    elif education == "B.Sc":
        if "Education_B.Sc" in new_person.columns:
            new_person["Education_B.Sc"] = 1
    elif education == "MBA":   # ✅ FIXED (missing case)
        if "Education_MBA" in new_person.columns:
            new_person["Education_MBA"] = 1

    # Department encoding
    if department == "IT":
        if "Department_IT" in new_person.columns:
            new_person["Department_IT"] = 1
    elif department == "Marketing":
        if "Department_Marketing" in new_person.columns:
            new_person["Department_Marketing"] = 1
    elif department == "Management":
        if "Department_Management" in new_person.columns:
            new_person["Department_Management"] = 1
    elif department == "Operations":
        if "Department_Operations" in new_person.columns:
            new_person["Department_Operations"] = 1

    # Prediction
    salary = model.predict(new_person)

    st.success(f"Predicted Salary: ₹{int(salary[0])}")