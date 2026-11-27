import streamlit as st
import pickle
import pandas as pd

with open('loan_model.pkl', 'rb') as f:
    model = pickle.load(f)
with open('columns.pkl', 'rb') as f:
    columns = pickle.load(f)

st.title("🏦 Loan Approval Predictor")

gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Dependents", [0, 1, 2, 3])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_emp = st.selectbox("Self Employed", ["Yes", "No"])
app_inc = st.number_input("Applicant Income", value=5000)
co_inc = st.number_input("Coapplicant Income", value=0)
loan_amt = st.number_input("Loan Amount", value=150)
loan_term = st.number_input("Loan Term (in days)", value=360)
credit = st.selectbox("Credit History", [1, 0])
area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

if st.button("Predict"):
    total = app_inc + co_inc
    emi = (loan_amt * 1000) / loan_term if loan_term != 0 else 0
    balance = total - emi

    data = {
        'Dependents': int(dependents),
        'ApplicantIncome': app_inc,
        'CoapplicantIncome': co_inc,
        'LoanAmount': loan_amt,
        'Loan_Amount_Term': loan_term,
        'Credit_History': credit,
        'TotalIncome': total,
        'EMI': emi,
        'Balance_Income': balance,
        'Gender_Male': 1 if gender == "Male" else 0,
        'Married_Yes': 1 if married == "Yes" else 0,
        'Education_Not Graduate': 1 if education == "Not Graduate" else 0,
        'Self_Employed_Yes': 1 if self_emp == "Yes" else 0,
        'Property_Area_Semiurban': 1 if area == "Semiurban" else 0,
        'Property_Area_Urban': 1 if area == "Urban" else 0,
    }

    df_input = pd.DataFrame([data])[columns]
    st.write("What model sees:", df_input)
    result = model.predict(df_input)[0]
    st.write(f"Model returned: {result}")

    if result == 1:
        st.success("✅ Loan APPROVED!")
    else:
        st.error("❌ Loan NOT Approved")