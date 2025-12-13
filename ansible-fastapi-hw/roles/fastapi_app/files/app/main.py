from fastapi import FastAPI

# Создаем экземпляр приложения FastAPI
app = FastAPI()

# Простой эндпоинт на корневой путь
@app.get("/")
def read_root():
    return {"message": "Hello, DevOps World!"}

