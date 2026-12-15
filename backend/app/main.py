from fastapi import FastAPI
from sqlalchemy import text
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth, items, characters
from app import models  # noqa: F401 - register SQLAlchemy models

app = FastAPI(title="Character Forge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def create_tables():
    # Для первого запуска. Для production рекомендуется Alembic migrations.
    Base.metadata.create_all(bind=engine)
    with engine.begin() as connection:
        connection.execute(text("ALTER TABLE characters ADD COLUMN IF NOT EXISTS name VARCHAR(80)"))

app.include_router(auth.router)
app.include_router(items.router)
app.include_router(characters.router)

@app.get("/")
def root():
    return {"status": "ok", "service": "CharCreator API"}
