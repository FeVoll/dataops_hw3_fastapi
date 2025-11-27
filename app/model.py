import random
from pydantic import BaseModel, Field


class ClientFeatures(BaseModel):
    age: int = Field(..., ge=18, description="Возраст клиента в полных годах")
    income: float = Field(..., ge=0, description="Ежемесячный доход клиента")
    months_on_book: int = Field(..., ge=0, description="Сколько месяцев клиент в банке")
    credit_limit: float = Field(..., ge=0, description="Кредитный лимит клиента")


def load_model() -> dict:
    print("Загрузка скоринговой модели...")
    return {"version": "1.0-tabular"}


def predict(model: dict, features: ClientFeatures) -> dict:
    if features.income == 0:
        raise ZeroDivisionError("Income must be greater than zero")

    if features.income > 50000 and features.credit_limit > 10000:
        score = random.uniform(0.7, 0.99)
        prediction = "low_risk"
    else:
        score = random.uniform(0.3, 0.69)
        prediction = "high_risk"

    return {
        "prediction": prediction,
        "score": round(score, 4),
        "model_version": model.get("version"),
    }
