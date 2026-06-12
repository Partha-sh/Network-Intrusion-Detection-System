from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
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

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"
MODEL_PATH = BASE_DIR / "nids_model1.pkl"

# Load model using an absolute path so startup works from any cwd.
model = joblib.load(MODEL_PATH)

app = FastAPI(
    title="Network Intrusion Detection System",
    version="1.0"
)

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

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
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health():
    return {"message": "Network Intrusion Detection API Running"}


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


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
