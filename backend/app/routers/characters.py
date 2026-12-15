from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import delete
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user

router = APIRouter(prefix="/characters", tags=["characters"])

def _validate_equipped(db: Session, equipped: dict[str, int]) -> dict[str, int]:
    """
    Проверяет, что все category_id и item_id существуют и item принадлежит категории.
    Возвращает нормализованный dict (ключи/значения как str/int).
    """
    if not equipped:
        return {}

    cat_ids = [int(k) for k in equipped.keys()]
    item_ids = [int(v) for v in equipped.values()]

    cats = {c.id for c in db.query(models.Category.id).filter(models.Category.id.in_(cat_ids))}
    items = {
        i.id: i.category_id
        for i in db.query(models.Item).filter(models.Item.id.in_(item_ids))
    }

    normalized: dict[str, int] = {}
    for cat_id_str, item_id in equipped.items():
        cat_id = int(cat_id_str)
        item_id = int(item_id)

        if cat_id not in cats:
            raise HTTPException(400, f"Категория {cat_id} не существует")
        if item_id not in items:
            raise HTTPException(400, f"Предмет {item_id} не существует")
        if items[item_id] != cat_id:
            raise HTTPException(400, f"Предмет {item_id} не принадлежит категории {cat_id}")

        normalized[str(cat_id)] = item_id

    return normalized

@router.post("/save", response_model=schemas.CharacterOut)
def save_character(
    payload: schemas.CharacterSave,
    db: Session = Depends(get_db),
    current: models.User = Depends(get_current_user),
):
    """
    Upsert: если payload.id передан и персонаж принадлежит юзеру — обновляем.
    Иначе — создаём нового.
    """
    equipped = _validate_equipped(db, payload.equipped)

    if payload.id is not None:
        char = db.get(models.Character, payload.id)
        if not char or char.user_id != current.id:
            raise HTTPException(404, "Персонаж не найден")
        if "name" in payload.model_fields_set:
            char.name = payload.name
        char.gender = payload.gender
        char.equipped = equipped
    else:
        char = models.Character(
            user_id=current.id,
            name=payload.name,
            gender=payload.gender,
            equipped=equipped,
        )
        db.add(char)

    db.commit()
    db.refresh(char)
    return char

@router.get("/{character_id}", response_model=schemas.CharacterOut)
def load_character(
    character_id: int,
    db: Session = Depends(get_db),
    current: models.User = Depends(get_current_user),
):
    char = db.get(models.Character, character_id)
    if not char or char.user_id != current.id:
        raise HTTPException(404, "Персонаж не найден")
    return char

@router.get("", response_model=list[schemas.CharacterOut])
def list_my_characters(
    db: Session = Depends(get_db),
    current: models.User = Depends(get_current_user),
):
    """Список всех персонажей юзера — пригодится для экрана 'мои персонажи'."""
    return db.query(models.Character).filter(models.Character.user_id == current.id).all()

@router.delete("/{character_id}", status_code=204)
def delete_character(
    character_id: int,
    db: Session = Depends(get_db),
    current: models.User = Depends(get_current_user),
):
    removed = db.execute(
        delete(models.Character)
        .where(models.Character.id == character_id, models.Character.user_id == current.id)
        .returning(models.Character.id)
    ).scalar_one_or_none()
    if removed is None:
        raise HTTPException(404, "Персонаж не найден")
    db.commit()
    return Response(status_code=204)
