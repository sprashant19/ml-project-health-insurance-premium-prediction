# 🩺 Health Insurance Cost Predictor

A machine learning web app that estimates a person's **annual health insurance premium** from their age, income, lifestyle and medical history. It also compares the **Bronze, Silver and Gold** plans side by side so you can see how the plan changes the cost.

**🔗 Live app:** https://ml-health-insurance-premium-predict.streamlit.app

<!-- Add a screenshot or GIF of the app here:
![App screenshot](screenshots/app.png)
-->

## Features

- Instant premium estimate from 12 input fields
- Monthly premium shown alongside the annual figure
- Side-by-side comparison of Bronze, Silver and Gold plans
- Separate models for younger and older customers, since their cost patterns differ
- Clean Streamlit interface that works in both light and dark mode

## Inputs

| Field | Type |
|---|---|
| Age | Number (18 to 100) |
| Number of Dependants | Number (0 to 20) |
| Income in Lakhs | Number (0 to 200) |
| Genetical Risk | Number (0 to 5) |
| Gender | Male, Female |
| Marital Status | Unmarried, Married |
| BMI Category | Normal, Overweight, Obesity, Underweight |
| Smoking Status | No Smoking, Occasional, Regular |
| Employment Status | Salaried, Self-Employed, Freelancer |
| Region | Northwest, Northeast, Southeast, Southwest |
| Medical History | No Disease, Diabetes, High blood pressure, Thyroid, Heart disease, and combinations |
| Insurance Plan | Bronze, Silver, Gold |

## Tech Stack

- **Language:** Python 3.11
- **ML:** scikit-learn, XGBoost
- **Data:** pandas, NumPy
- **Model storage:** joblib
- **App and deployment:** Streamlit, Streamlit Community Cloud

## How It Works

1. The user fills in the form in the Streamlit app (`main.py`).
2. The inputs are passed to `predict()` in `prediction_helper.py`.
3. The helper preprocesses the inputs (encoding and scaling) the same way as during training.
4. Depending on age, the input goes to the model for younger customers (`model_young.joblib`) or for everyone else (`model_rest.joblib`).
5. The predicted premium is shown on screen, along with the cost under all three plans.

## Project Structure

```
ml-project-health-insurance-premium-prediction/
├── main.py                 # Streamlit app (UI)
├── prediction_helper.py    # Preprocessing and prediction logic
├── model_young.joblib      # Trained model for younger customers
├── model_rest.joblib       # Trained model for all other customers
├── requirements.txt        # Pinned dependencies
└── README.md
```

## Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/sprashant19/ml-project-health-insurance-premium-prediction.git
cd ml-project-health-insurance-premium-prediction

# 2. Create and activate a virtual environment
python -m venv venv
source venv/Scripts/activate      # Windows (Git Bash)
# source venv/bin/activate        # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run main.py
```

The app opens at http://localhost:8501.

## Dependencies

The trained models must be loaded with the same library versions they were saved with, so versions are pinned in `requirements.txt`:

```
streamlit==1.22.0
numpy==1.25.0
pandas==2.0.2
scikit-learn==1.3.0
xgboost==2.0.3
joblib==1.3.2
pyarrow<15
```

## Model Performance

<!-- Fill in your own results, for example:
| Model | R² | MAE |
|---|---|---|
| Young | 0.00 | 0.00 |
| Rest  | 0.00 | 0.00 |
-->

## Notes

- Predictions are **estimates** based on the training data and are not an official insurance quote.
- If you retrain the models, save them with the same library versions listed above, or update `requirements.txt` to match.


## Author

**S Prashant**
GitHub: [@sprashant19](https://github.com/sprashant19)
