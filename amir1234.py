from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Простая база данных (в памяти)
users_db = {}

# Модель данных для регистрации
class User(BaseModel):
    username: str
    password: str

# Регистрация нового пользователя
@app.post("/register/")
def register(user: User):
    if user.username in users_db:
        return {"message": "Такой пользователь уже существует!"}
    users_db[user.username] = user.password
    return {"message": f"Пользователь {user.username} успешно зарегистрирован!"}

# Авторизация пользователя
@app.post("/login/")
def login(user: User):
    if user.username not in users_db:
        return {"message": "Пользователь не найден!"}
    if users_db[user.username] != user.password:
        return {"message": "Неверный пароль!"}
    return {"message": f"Добро пожаловать, {user.username}!"}
