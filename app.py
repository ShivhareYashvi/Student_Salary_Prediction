import streamlit as st
import numpy as np
import pickle

# Load model and columns
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# Title
st.title("🎓 Student Salary Prediction")

st.write("Fill student details:")

# Inputs
ssc_p = st.slider("SSC %", 0.0, 100.0)
hsc_p = st.slider("HSC %", 0.0, 100.0)
degree_p = st.slider("Degree %", 0.0, 100.0)
mba_p = st.slider("MBA %", 0.0, 100.0)
workex = st.selectbox("Work Experience", [0, 1])
year = st.selectbox("Years After Graduation", [0, 1])


# Create input array
input_data = np.zeros(len(columns))

mapping = {
    'ssc_p': ssc_p,
    'hsc_p': hsc_p,
    'degree_p': degree_p,
    'mba_p': mba_p,
    'workex': workex
}

for col in mapping:
    if col in columns:
        input_data[columns.index(col)] = mapping[col]

# Prediction
prediction = model.predict([input_data])[0]

# Base salary logic
if prediction == 1:
    base_salary = 500000
    st.success("💰 High Salary Category")
else:
    base_salary = 200000
    st.warning("📉 Low Salary Category")

# 🔥 Dynamic increment based on year
increment_rate = 0.10  # 10% per year
final_salary = base_salary * (1 + increment_rate * year)

# Output
st.info(f"💼 Estimated Salary: ₹{int(base_salary)}")

if year > 0:
    st.success(f"📈 Salary after {year} year(s): ₹{int(final_salary)}")