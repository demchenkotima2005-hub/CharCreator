"""Import db.json or the project sprite directory into the API database.

Usage: python seed_from_json.py /path/to/db.json
       python seed_from_json.py ../frontend/public/sprites
Local sprites are organized as <male|female|both>/<category>/<file>.
"""
import json
import sys
from pathlib import Path
from urllib.parse import quote
from app.database import Base, engine, SessionLocal
from app.models import Category, Item

ALIASES = {"bodies": "body", "pants": "bottom", "shirt": "outerwear", "shirts": "outerwear"}
CODES = [
    "body", "eyes", "eyebrows", "nose", "mouth", "ears", "hair",
    "wings", "horns", "tails", "outerwear", "bottom", "shoes",
    "hats", "belts", "gloves", "neck", "background", "face",
]

if len(sys.argv) != 2:
    raise SystemExit("Укажите путь к db.json или к frontend/public/sprites")

source = Path(sys.argv[1])
if source.is_dir():
    data = {}
    for gender in ("male", "female", "both"):
        data[gender] = {
            code: [
                {"url": "/sprites/" + quote(file.relative_to(source).as_posix())}
                for file in sorted((source / gender / code).glob("*.png"))
            ]
            for code in CODES
        }
else:
    data = json.loads(source.read_text(encoding="utf-8"))

Base.metadata.create_all(bind=engine)
count = 0
with SessionLocal() as db:
    by_code = {row.code: row for row in db.query(Category).all()}
    for code in CODES:
        if code not in by_code:
            row = Category(code=code)
            db.add(row)
            by_code[code] = row
    db.flush()

    existing = set(db.query(Item.category_id, Item.sprite_url))
    for gender in ("male", "female", "both"):
        for old_code, entries in data.get(gender, {}).items():
            category = by_code.get(ALIASES.get(old_code, old_code))
            if category is None or not isinstance(entries, list):
                continue
            for entry in entries:
                url = (entry.get("url") or entry.get("sprite_url")) if isinstance(entry, dict) else None
                if not url or (category.id, url) in existing:
                    continue
                db.add(Item(category_id=category.id, sprite_url=url))
                existing.add((category.id, url))
                count += 1
    db.commit()

print(f"Импорт завершён. Добавлено предметов: {count}")
