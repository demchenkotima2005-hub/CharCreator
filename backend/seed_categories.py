"""Run after configuring DATABASE_URL: python seed_categories.py"""
from app.database import Base, engine, SessionLocal
from app.models import Category

CATEGORIES = [
    "body", "eyes", "eyebrows", "nose", "mouth", "ears", "hair",
    "wings", "horns", "tails", "outerwear", "bottom", "shoes",
    "hats", "belts", "gloves", "neck", "background",
]

Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    existing = {row.code for row in db.query(Category).all()}
    for code in CATEGORIES:
        if code not in existing:
            db.add(Category(code=code))
    db.commit()
print("Категории созданы.")
