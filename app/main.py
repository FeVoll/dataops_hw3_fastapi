from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from .model import ClientFeatures, load_model, predict

app = FastAPI(
    title="Client Scoring Service",
    description="Простой API для скоринговой модели (заглушка) на FastAPI.",
    version="1.0.0",
)

model = None


def ensure_model() -> dict:
    global model
    if model is None:
        model = load_model()
    return model


@app.on_event("startup")
def startup_event() -> None:
    ensure_model()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/predict")
def predict_client_risk(features: ClientFeatures):
    model_instance = ensure_model()
    try:
        result = predict(model_instance, features)
    except ZeroDivisionError as exc:
        raise HTTPException(status_code=500, detail=f"Internal model error: {exc}") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Unexpected error: {exc}") from exc
    return JSONResponse(content=result)
