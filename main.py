# codebasics ML course: codebasics.io, all rights reserverd

import streamlit as st
from prediction_helper import predict

st.set_page_config(
    page_title='Health Insurance Cost Predictor',
    page_icon='🩺',
    layout='centered',
)

# ---------- Styling ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --ink: #12263A;
        --muted: #5B6B7A;
        --teal: #0E7C7B;
        --teal-dark: #0A5C5B;
        --mist: #EEF6F5;
        --line: #D8E5E3;
        --amber: #F2B544;
    }

    html, body, [class*="css"] { font-family: 'Manrope', sans-serif; color: var(--ink); }
    .stApp { background: #F7FAFA; }
    #MainMenu, footer { visibility: hidden; }
    .block-container { padding-top: 2rem; max-width: 880px; }

    .hero {
        background: linear-gradient(135deg, var(--teal-dark) 0%, var(--teal) 100%);
        border-radius: 20px;
        padding: 2rem 2.2rem;
        color: #fff;
        margin-bottom: 1.6rem;
    }
    .hero h1 { color: #fff; font-weight: 800; font-size: 2rem; margin: 0 0 .4rem 0; padding: 0; }
    .hero p { color: #D6EFEC; font-size: 1rem; margin: 0; }

    .section-title {
        font-weight: 700; font-size: 1.05rem; color: var(--teal-dark);
        margin: 1.4rem 0 .2rem 0; padding-bottom: .4rem;
        border-bottom: 2px solid var(--line);
    }

    label, .stSelectbox label, .stNumberInput label { font-weight: 600 !important; color: var(--ink) !important; }

    div[data-baseweb="select"] > div, .stNumberInput input {
        border-radius: 10px !important;
        border-color: var(--line) !important;
        background: #fff !important;
    }

    .stButton > button, .stFormSubmitButton > button, button[kind="primaryFormSubmit"], button[kind="secondaryFormSubmit"] {
        width: 100%;
        background: var(--teal);
        color: #fff;
        font-weight: 700;
        font-size: 1.05rem;
        border: none;
        border-radius: 12px;
        padding: .75rem 1rem;
        margin-top: 1rem;
        transition: background .15s ease;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover,
    button[kind="primaryFormSubmit"]:hover, button[kind="secondaryFormSubmit"]:hover {
        background: var(--teal-dark); color: #fff; border: none;
    }
    .stButton > button:focus-visible, button[kind="secondaryFormSubmit"]:focus-visible {
        outline: 3px solid var(--amber); outline-offset: 2px;
    }

    .result {
        background: #fff;
        border: 1px solid var(--line);
        border-left: 8px solid var(--amber);
        border-radius: 16px;
        padding: 1.4rem 1.8rem;
        margin-top: 1.6rem;
    }
    .result .label { color: var(--muted); font-weight: 600; font-size: .95rem; margin-bottom: .2rem; }
    .result .amount { font-size: 2.6rem; font-weight: 800; color: var(--ink); line-height: 1.1; }
    .result .note { color: var(--muted); font-size: .85rem; margin-top: .5rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Header ----------
st.markdown(
    """
    <div class="hero">
        <h1>Health Insurance Cost Predictor</h1>
        <p>Fill in the details below to estimate your annual insurance premium.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

categorical_options = {
    'Gender': ['Male', 'Female'],
    'Marital Status': ['Unmarried', 'Married'],
    'BMI Category': ['Normal', 'Obesity', 'Overweight', 'Underweight'],
    'Smoking Status': ['No Smoking', 'Regular', 'Occasional'],
    'Employment Status': ['Salaried', 'Self-Employed', 'Freelancer', ''],
    'Region': ['Northwest', 'Southeast', 'Northeast', 'Southwest'],
    'Medical History': [
        'No Disease', 'Diabetes', 'High blood pressure', 'Diabetes & High blood pressure',
        'Thyroid', 'Heart disease', 'High blood pressure & Heart disease', 'Diabetes & Thyroid',
        'Diabetes & Heart disease'
    ],
    'Insurance Plan': ['Bronze', 'Silver', 'Gold']
}

# ---------- Form ----------
with st.form('premium_form'):

    st.markdown('<div class="section-title">About you</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input('Age', min_value=18, step=1, max_value=100, value=30)
    with c2:
        gender = st.selectbox('Gender', categorical_options['Gender'])
    with c3:
        marital_status = st.selectbox('Marital Status', categorical_options['Marital Status'])

    c1, c2, c3 = st.columns(3)
    with c1:
        number_of_dependants = st.number_input('Number of Dependants', min_value=0, step=1, max_value=20)
    with c2:
        region = st.selectbox('Region', categorical_options['Region'])
    with c3:
        employment_status = st.selectbox(
            'Employment Status',
            categorical_options['Employment Status'],
            format_func=lambda x: x if x else 'Not specified',
        )

    st.markdown('<div class="section-title">Income and health</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        income_lakhs = st.number_input('Income in Lakhs', step=1, min_value=0, max_value=200)
    with c2:
        genetical_risk = st.number_input('Genetical Risk (0-5)', step=1, min_value=0, max_value=5)
    with c3:
        bmi_category = st.selectbox('BMI Category', categorical_options['BMI Category'])

    c1, c2 = st.columns(2)
    with c1:
        smoking_status = st.selectbox('Smoking Status', categorical_options['Smoking Status'])
    with c2:
        medical_history = st.selectbox('Medical History', categorical_options['Medical History'])

    st.markdown('<div class="section-title">Your plan</div>', unsafe_allow_html=True)
    insurance_plan = st.selectbox('Insurance Plan', categorical_options['Insurance Plan'])

    submitted = st.form_submit_button('Predict')

# ---------- Prediction ----------
if submitted:
    input_dict = {
        'Age': age,
        'Number of Dependants': number_of_dependants,
        'Income in Lakhs': income_lakhs,
        'Genetical Risk': genetical_risk,
        'Insurance Plan': insurance_plan,
        'Employment Status': employment_status,
        'Gender': gender,
        'Marital Status': marital_status,
        'BMI Category': bmi_category,
        'Smoking Status': smoking_status,
        'Region': region,
        'Medical History': medical_history
    }

    with st.spinner('Calculating your premium...'):
        prediction = predict(input_dict)

    try:
        shown = f'₹ {float(prediction):,.0f}'
    except (TypeError, ValueError):
        shown = str(prediction)

    st.markdown(
        f"""
        <div class="result">
            <div class="label">Predicted Health Insurance Cost</div>
            <div class="amount">{shown}</div>
            <div class="note">This is an estimate based on the details you entered.</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
