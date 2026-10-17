from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import auth, items, characters

app = FastAPI(title="Character Forge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # vue dev-сервер
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(items.router)
app.include_router(characters.router)

@app.get("/")
def root():
    return {"status": "ok"}