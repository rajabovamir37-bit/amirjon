from typing import Annotated, Optional
from fastapi import FastAPI, Query, Path, File, UploadFile, Depends, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
# ------------------------
# Pydantic модель для body
# ------------------------
class User(BaseModel):
    username: str
    age: int
# ------------------------
# Зависимость
# ------------------------
async def common_parameters(
    q: Optional[str] = None, skip: int = 0, limit: int = 10
):
    return {"q": q, "skip": skip, "limit": limit}
# ------------------------
# POST запрос с body и зависимостью через Annotated
# ------------------------
CommonsDep = Annotated[dict, Depends(common_parameters)]
UserBody = Annotated[User, Depends()]  # Body передаётся через User, можно напрямую
@app.post("/users/", status_code=status.HTTP_201_CREATED)
async def create_user(user: Annotated[User, ], commons: CommonsDep):
    if user.age < 18:
        raise HTTPException(status_code=400, detail="Возраст должен быть >= 18")
    return {"user": user, "params": commons}
# ------------------------
# GET запрос с query и path через Annotated
# ------------------------
@app.get("/items/{item_id}")
async def read_item(
    item_id: Annotated[int, Path(..., description="ID элемента в пути")],
    q: Annotated[Optional[str], Query(None, max_length=50)] = None,
):
    return {"item_id": item_id, "q": q}
# ------------------------
# POST запрос для загрузки файла через Annotated
# ------------------------
@app.post("/upload/")
async def upload_file(
    file: Annotated[UploadFile, File(...)]
):
    content = await file.read()
    return {"filename": file.filename, "size": len(content)}
