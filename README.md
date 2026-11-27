# Loan Approval Predictor

This app predicts if a loan will be approved or not.

You enter details like income, loan amount, and credit history, and the app tells you if the loan will likely be **Approved** or **Not Approved**.
**Try it live here:** https://loan-approval-predictor-eswjnkezxcmrgtmhyktah6.streamlit.app/

## How I Built The Model (Step by Step)

This is how the model was developed, from data to prediction:

### Step 1: Get the Data
I used a loan dataset that has past loan applications.
Each row is one person who applied for a loan before, and whether they were approved or not.

### Step 2: Clean the Data
Before training, I cleaned the data:
- Filled missing values (for example, missing LoanAmount or Credit_History)
- Changed text to numbers the model can understand:
    - Gender: Male = 1, Female = 0
    - Married: Yes = 1, No = 0
    - Education: Graduate = 1, Not Graduate = 0
    - Self_Employed: Yes = 1, No = 0
    - Property_Area: Urban = 2, Semiurban = 1, Rural = 0
- Removed columns that were not needed, like Loan_ID

### Step 3: Split the Data
I split the data into two parts:
- **Training set (80%)** - to teach the model
- **Testing set (20%)** - to check if the model is correct on new data it has never seen

### Step 4: Train the Model
I trained a Machine Learning model (Logistic Regression) using Scikit-Learn.
The model learned patterns, for example:
- People with Credit_History = 1 are more likely to be approved
- People with high income and low loan amount are more likely to be approved

### Step 5: Test the Model
I tested the model on the testing set and checked its accuracy.
Then I saved the trained model as `loan_model.pkl` so the app can use it without training again.

### Step 6: Build the App
I built the app with Streamlit in `app.py`:
1. The app shows a form for the user to enter details
2. It loads `loan_model.pkl`
3. It sends the details to the model
4. The model returns 1 (Approved) or 0 (Not Approved)
5. The app shows the result to the user

## How to Run It On Your Computer

1. Install what it needs:
pip install -r requirements.txt

2. Start the app:
streamlit run app.py


## What I Used
- Python
- Pandas - for cleaning data
- Scikit-Learn - for training the model
- Streamlit - for the web app

## Files in This Project
- `app.py` - The Streamlit app, takes user input and shows prediction
- `loan_model.pkl` - The saved trained model
- `requirements.txt` - List of libraries to install
- `README.md` - This explanation

## Example to Try
Enter this to get **Approved**:
- ApplicantIncome: 8000
- CoapplicantIncome: 3000
- LoanAmount: 150
- Loan_Amount_Term: 360
- Credit_History: 1.0
- Property_Area: Urban

Made by Chioma P.