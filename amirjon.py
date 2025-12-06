from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

app = FastAPI()

# Модель данных с валидацией
class User(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    age: int = Field(..., ge=0, le=120)
    email: EmailStr

# POST маршрут для создания нового пользователя
@app.post("/users")
def create_user(user: User):
    return {"message": "Пользователь создан", "user": user}

# PUT маршрут для обновления данных пользователя
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User):
    return {"message": "Данные пользователя обновлены", "user_id": user_id, "user": user}
