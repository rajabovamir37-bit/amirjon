from typing import Annotated, Union, List, Optional

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select, Relationship

# ------------------------
# Модели данных
# ------------------------
class Skill(SQLModel, table=True):
    id: Union[int, None] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    level: Optional[int] = Field(default=None, index=True)
    description: str
    hero_id: Optional[int] = Field(default=None, foreign_key="hero.id")  # Связь с героем


class Hero(SQLModel, table=True):
    id: Union[int, None] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    age: Optional[int] = Field(default=None, index=True)
    secret_name: str
    skills: List[Skill] = Relationship(back_populates="hero")  # Список навыков


# Связь с обратной стороны
Skill.hero = Relationship(back_populates="skills")

# ------------------------
# Настройка базы данных
# ------------------------
sqlite_file_name = "amirjon1234.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]

# ------------------------
# Инициализация FastAPI
# ------------------------
app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# ------------------------
# CRUD для Hero
# ------------------------
@app.post("/heroes/")
def create_hero(hero: Hero, session: SessionDep) -> Hero:
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@app.get("/heroes/")
def read_heroes(session: SessionDep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100) -> List[Hero]:
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return heroes


@app.get("/heroes/{hero_id}")
def read_hero(hero_id: int, session: SessionDep) -> Hero:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


@app.put("/heroes/{hero_id}")
def update_hero(hero_id: int, updated_hero: Hero, session: SessionDep) -> Hero:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    
    hero.name = updated_hero.name
    hero.age = updated_hero.age
    hero.secret_name = updated_hero.secret_name

    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@app.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int, session: SessionDep):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}

# ------------------------
# CRUD для Skill
# ------------------------
@app.post("/skills/")
def create_skill(skill: Skill, session: SessionDep) -> Skill:
    if skill.hero_id:
        hero = session.get(Hero, skill.hero_id)
        if not hero:
            raise HTTPException(status_code=404, detail="Hero not found")
    session.add(skill)
    session.commit()
    session.refresh(skill)
    return skill


@app.get("/skills/")
def read_skills(session: SessionDep, offset: int = 0, limit: Annotated[int, Query(le=100)] = 100) -> List[Skill]:
    skills = session.exec(select(Skill).offset(offset).limit(limit)).all()
    return skills


@app.get("/skills/{skill_id}")
def read_skill(skill_id: int, session: SessionDep) -> Skill:
    skill = session.get(Skill, skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    return skill


@app.put("/skills/{skill_id}")
def update_skill(skill_id: int, updated_skill: Skill, session: SessionDep) -> Skill:
    skill = session.get(Skill, skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    
    skill.name = updated_skill.name
    skill.level = updated_skill.level
    skill.description = updated_skill.description
    skill.hero_id = updated_skill.hero_id

    session.add(skill)
    session.commit()
    
    session.refresh(skill)
    return skill

@app.delete("/skills/{skill_id}")
def delete_skill(skill_id: int, session: SessionDep):
    skill = session.get(Skill, skill_id)
    if not skill:
        raise HTTPException(status_code=404, detail="Skill not found")
    session.delete(skill)
    session.commit()
    return {"ok": True}
