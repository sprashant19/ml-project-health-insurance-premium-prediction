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
.block-container { padding-top: 2rem; max-width: 900px; }

/* Hero */
.hero {
    position: relative; overflow: hidden;
    background: linear-gradient(135deg, #083F3F 0%, var(--teal) 100%);
    border-radius: 22px; padding: 2.2rem 2.4rem 3.4rem 2.4rem;
    color: #fff; margin-bottom: 1.4rem;
}
.hero h1 { color: #fff; font-weight: 800; font-size: 2.1rem; margin: 0 0 .5rem 0; padding: 0; line-height: 1.15; }
.hero p { color: #CFEBE8; font-size: 1.02rem; margin: 0; max-width: 34rem; }
.hero svg { position: absolute; left: 0; bottom: 0; width: 100%; height: 56px; }
.hero .ecg {
    fill: none; stroke: var(--amber); stroke-width: 2.5; stroke-linecap: round; stroke-linejoin: round;
    stroke-dasharray: 1200; stroke-dashoffset: 1200; animation: draw 2.4s ease-out .3s forwards;
}
@keyframes draw { to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .hero .ecg { animation: none; stroke-dashoffset: 0; } }

/* Form */
.section-title {
    font-weight: 700; font-size: 1.05rem; color: var(--teal-dark);
    margin: 1.3rem 0 .2rem 0; padding-bottom: .4rem; border-bottom: 2px solid var(--line);
}
label, .stSelectbox label, .stNumberInput label { font-weight: 600 !important; color: var(--ink) !important; }
div[data-baseweb="select"] > div, .stNumberInput input {
    border-radius: 10px !important; border-color: var(--line) !important; background: #fff !important;
}
[data-testid="stForm"] {
    background: #fff; border: 1px solid var(--line); border-radius: 20px; padding: .6rem 1.6rem 1.6rem 1.6rem;
    box-shadow: 0 6px 24px rgba(14, 124, 123, .06);
}

.stButton > button, .stFormSubmitButton > button,
button[kind="primaryFormSubmit"], button[kind="secondaryFormSubmit"] {
    width: 100%; background: var(--teal); color: #fff; font-weight: 700; font-size: 1.08rem;
    border: none; border-radius: 12px; padding: .8rem 1rem; margin-top: 1.2rem;
    transition: background .15s ease, transform .1s ease;
}
.stButton > button:hover, .stFormSubmitButton > button:hover,
button[kind="primaryFormSubmit"]:hover, button[kind="secondaryFormSubmit"]:hover {
    background: var(--teal-dark); color: #fff; border: none;
}
button[kind="secondaryFormSubmit"]:active { transform: scale(.99); }
button[kind="secondaryFormSubmit"]:focus-visible { outline: 3px solid var(--amber); outline-offset: 2px; }

/* Result */
.result {
    background: #fff; border: 1px solid var(--line); border-left: 8px solid var(--amber);
    border-radius: 18px; padding: 1.5rem 1.9rem; margin-top: 1.8rem;
    box-shadow: 0 6px 24px rgba(18, 38, 58, .06);
}
.result .label { color: var(--muted); font-weight: 600; font-size: .95rem; margin-bottom: .2rem; }
.result .amount { font-size: 2.9rem; font-weight: 800; color: var(--ink); line-height: 1.1; }
.result .monthly { color: var(--teal-dark); font-weight: 700; font-size: 1.05rem; margin-top: .3rem; }
.chips { display: flex; flex-wrap: wrap; gap: .45rem; margin-top: 1rem; }
.chip {
    background: var(--mist); color: var(--teal-dark); border: 1px solid var(--line);
    border-radius: 999px; padding: .25rem .8rem; font-size: .82rem; font-weight: 600;
}
.result .note { color: var(--muted); font-size: .82rem; margin-top: 1rem; }

/* Plan comparison */
.cmp-title { font-weight: 700; font-size: 1.05rem; margin: 1.6rem 0 .6rem 0; color: var(--ink); }
.plans { display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; }
.plan {
    background: #fff; border: 1.5px solid var(--line); border-radius: 16px; padding: 1rem 1.1rem;
}
.plan.sel { border-color: var(--teal); background: var(--mist); }
.plan .name { font-weight: 700; color: var(--muted); font-size: .9rem; }
.plan.sel .name { color: var(--teal-dark); }
.plan .price { font-weight: 800; font-size: 1.35rem; margin-top: .2rem; }
.plan .tag { font-size: .75rem; font-weight: 700; color: var(--teal-dark); margin-top: .35rem; min-height: 1rem; }
@media (max-width: 640px) { .plans { grid-template-columns: 1fr; } .hero h1 { font-size: 1.6rem; } }
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Header ----------
hero_html = (
    '<div class="hero">'
    '<h1>Health Insurance Cost Predictor</h1>'
    '<p>Enter a few details and get an instant estimate of your annual premium, '
    'with a side-by-side look at all three plans.</p>'
    '<svg viewBox="0 0 1200 56" preserveAspectRatio="none" aria-hidden="true">'
    '<path class="ecg" d="M0 34 H300 L330 34 L350 8 L375 50 L395 22 L410 34 H700 L730 34 '
    'L750 8 L775 50 L795 22 L810 34 H1200"/></svg>'
    '</div>'
)
st.markdown(hero_html, unsafe_allow_html=True)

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

    submitted = st.form_submit_button('Predict my premium')


def to_number(value):
    """Convert model output (number, numpy value or 1-element array) to float, else None."""
    try:
        return float(value)
    except (TypeError, ValueError):
        try:
            return float(value[0])
        except Exception:
            return None


def money(value):
    return f'₹ {value:,.0f}'


# ---------- Prediction ----------
if submitted:
    base_input = {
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
        prediction = predict(base_input)
        plan_prices = {}
        for plan in categorical_options['Insurance Plan']:
            try:
                plan_prices[plan] = to_number(predict({**base_input, 'Insurance Plan': plan}))
            except Exception:
                plan_prices[plan] = None

    amount = to_number(prediction)
    chips = ''.join(
        f'<span class="chip">{c}</span>'
        for c in [
            f'{age} yrs', gender, marital_status, region, f'BMI: {bmi_category}',
            smoking_status, medical_history, f'{insurance_plan} plan',
        ]
    )

    if amount is not None:
        main_html = (
            '<div class="result">'
            '<div class="label">Estimated annual premium</div>'
            f'<div class="amount">{money(amount)}</div>'
            f'<div class="monthly">About {money(amount / 12)} per month</div>'
            f'<div class="chips">{chips}</div>'
            '<div class="note">This is an estimate based on the details you entered, not a final quote.</div>'
            '</div>'
        )
    else:
        main_html = (
            '<div class="result">'
            '<div class="label">Predicted Health Insurance Cost</div>'
            f'<div class="amount">{prediction}</div>'
            f'<div class="chips">{chips}</div>'
            '</div>'
        )
    st.markdown(main_html, unsafe_allow_html=True)

    # Plan comparison
    valid = {k: v for k, v in plan_prices.items() if v is not None}
    if len(valid) == 3:
        cheapest = min(valid, key=valid.get)
        cards = ''
        for plan, price in valid.items():
            cls = 'plan sel' if plan == insurance_plan else 'plan'
            tag = 'Your choice' if plan == insurance_plan else ''
            if plan == cheapest:
                tag = (tag + ' · ' if tag else '') + 'Lowest cost'
            cards += (
                f'<div class="{cls}"><div class="name">{plan}</div>'
                f'<div class="price">{money(price)}</div>'
                f'<div class="tag">{tag}</div></div>'
            )
        st.markdown(
            '<div class="cmp-title">How the plans compare for you</div>'
            f'<div class="plans">{cards}</div>',
            unsafe_allow_html=True,
        )
