from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/categories", response_model=list[schemas.CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    """Справочник слотов — удобно для отрисовки панели на фронте."""
    return db.query(models.Category).order_by(models.Category.id).all()

@router.get("", response_model=list[schemas.ItemOut])
def list_items(category_id: int | None = None, db: Session = Depends(get_db)):
    """
    Возвращает предметы. Если передан category_id — только из этой категории.
    Пол персонажа не фильтрует предметы: в таблице items нет такого столбца.
    """
    q = db.query(models.Item)
    if category_id is not None:
        q = q.filter(models.Item.category_id == category_id)
    return q.order_by(models.Item.id).all()