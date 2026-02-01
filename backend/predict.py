import joblib
import pandas as pd
from Transformers_pkg.preprocessing import TextPreprocessor
from pathlib import Path

model = joblib.load("models/phishing_email_pipeline_v1.joblib")
def Predict(text : str):
    df = pd.DataFrame({"Email Text":[text]})
    res = model.predict(df)[0]
    if res ==1:
        return "Phishing Email"
    elif res==0:
        return "Safe Email"
    else:
        return "Not predicted"
