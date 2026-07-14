import pickle
import pandas as pd
from schema import PredictionResponse

# 3. Load model artifacts into memory when the script starts
with open("model/interest_rate_model.pkl", "rb") as f:
    model = pickle.load(f)
with open("model/feature_columns.pkl", "rb") as f:
    features = pickle.load(f)
with open("model/threshold.pkl", "rb") as f:
    threshold = float(pickle.load(f))


def predict_function(payload):
        data = payload.model_dump(by_alias=True)
        df = pd.DataFrame([data])

        prob = float(model.predict_proba(df)[0][1])

        pred_class = 1 if prob >= threshold else 0

        return PredictionResponse(
            prediction="Rate Increase" if pred_class else "No Rate Increase",
            prediction_class=pred_class,
            probability=round(prob, 4),
            threshold=threshold,
        )
