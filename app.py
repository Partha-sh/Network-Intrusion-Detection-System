from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import sklearn.compose._column_transformer as _column_transformer

# Patch missing sklearn internal class used by the saved model pickle.
# This is required when the model was trained with an older scikit-learn version.
if not hasattr(_column_transformer, "_RemainderColsList"):
    class _RemainderColsList(list):
        pass

    _column_transformer._RemainderColsList = _RemainderColsList

# Load model
model = joblib.load("nids_model1.pkl")

app = FastAPI(
    title="Network Intrusion Detection System",
    version="1.0"
)

# Request Schema
class NetworkRequest(BaseModel):
    duration: int
    protocol_type: str
    service: str
    flag: str
    src_bytes: int
    dst_bytes: int
    land: int
    wrong_fragment: int
    urgent: int
    hot: int
    num_failed_logins: int
    logged_in: int
    num_compromised: int
    root_shell: int
    su_attempted: int
    num_root: int
    num_file_creations: int
    num_shells: int
    num_access_files: int
    num_outbound_cmds: int
    is_host_login: int
    is_guest_login: int
    count: int
    srv_count: int
    serror_rate: float
    srv_serror_rate: float
    rerror_rate: float
    srv_rerror_rate: float
    same_srv_rate: float
    diff_srv_rate: float
    srv_diff_host_rate: float
    dst_host_count: int
    dst_host_srv_count: int
    dst_host_same_srv_rate: float
    dst_host_diff_srv_rate: float
    dst_host_same_src_port_rate: float
    dst_host_srv_diff_host_rate: float
    dst_host_serror_rate: float
    dst_host_srv_serror_rate: float
    dst_host_rerror_rate: float
    dst_host_srv_rerror_rate: float


@app.get("/")
def home():
    return {
        "message": "Network Intrusion Detection API Running"
    }


@app.post("/predict")
def predict(data: NetworkRequest):

    payload = data.model_dump() if hasattr(data, "model_dump") else data.dict()
    df = pd.DataFrame([payload])

    if hasattr(model, "predict_proba"):
        probability = model.predict_proba(df)[0][1]
    else:
        probability = float(model.predict(df)[0])

    threshold = 0.04

    prediction = int(probability >= threshold)

    label = "Attack" if prediction == 1 else "Normal"

    return {
        "prediction": label,
        "attack_probability": round(float(probability), 4),
        "threshold": threshold
    }