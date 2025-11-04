import streamlit as st
import pandas as pd
import joblib
import numpy as np

st.set_page_config(page_title='Churn Predictor', layout='centered')
st.title('Telecom Customer Churn Predictor')

# Load model + feature columns
@st.cache_resource
def load_model():
    model = joblib.load('C:/Users/IT Tech/OneDrive/Desktop/Project Churn/app/models/rf_churn.pkl')
    cols = joblib.load('C:/Users/IT Tech/OneDrive/Desktop/Project Churn/app/models/feature_columns.pkl')
    return model, cols

model, feature_cols = load_model()

st.markdown("Enter customer attributes to get a churn probability.")

col1, col2 = st.columns(2)
with col1:
    tenure = st.number_input('Tenure (months)', min_value=0, max_value=200, value=12)
    monthly_charges = st.number_input('Monthly charges', min_value=0.0, value=70.0)
    total_charges = st.number_input('Total charges', min_value=0.0, value=700.0)
with col2:
    contract = st.selectbox('Contract', ['Month-to-month', 'One year', 'Two year'])
    internet_service = st.selectbox('Internet service', ['DSL', 'Fiber optic', 'No'])
    online_security = st.selectbox('Online security', ['Yes', 'No', 'No internet service'])

if st.button('Predict'):
    input_df = pd.DataFrame([{
        'tenure': tenure,
        'monthly_charges': monthly_charges,
        'total_charges': total_charges,
        'contract': contract,
        'internet_service': internet_service,
        'online_security': online_security
    }])

    # One-hot encode using training categories
    input_encoded = pd.get_dummies(input_df)

    # Align with training columns
    aligned = input_encoded.reindex(columns=feature_cols, fill_value=0)

    try:
        prob = model.predict_proba(aligned)[:, 1][0]
        st.metric('Churn probability', f"{prob:.2%}")
    except Exception as e:
        st.error(f"Prediction failed: {e}")
        st.write("Columns expected by model:", feature_cols)
        st.write("Columns in current input:", aligned.columns.tolist())
