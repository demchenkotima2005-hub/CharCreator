from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from app.database import get_db
from app import models, schemas
from app.auth import hash_password, verify_password, create_access_token, get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=schemas.Token, status_code=201)
def register(payload: schemas.UserRegister, db: Session = Depends(get_db)):
    exists = db.query(models.User).filter(
        or_(models.User.email == payload.email,
            models.User.username == payload.username)
    ).first()
    if exists:
        raise HTTPException(400, "Email или username уже занят")

    user = models.User(
        email=payload.email,
        username=payload.username,
        password_hash=hash_password(payload.password),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return schemas.Token(
        access_token=create_access_token(user.id),
        user=schemas.UserOut.model_validate(user),
    )

@router.post("/login", response_model=schemas.Token)
def login(payload: schemas.UserLogin, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Неверные данные")

    return schemas.Token(
        access_token=create_access_token(user.id),
        user=schemas.UserOut.model_validate(user),
    )

@router.get("/me", response_model=schemas.UserOut)
def me(current: models.User = Depends(get_current_user)):
    return current

def require_password(user: models.User, password: str):
    if not verify_password(password, user.password_hash):
        raise HTTPException(400, "Текущий пароль указан неверно")


@router.patch("/me", response_model=schemas.UserOut)
def update_profile(
    payload: schemas.ProfileUpdate,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    require_password(current, payload.current_password)
    current.email = payload.email
    current.username = payload.username
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Эта почта или имя пользователя уже заняты")
    db.refresh(current)
    return current


@router.patch("/me/password", status_code=204)
def update_password(
    payload: schemas.PasswordUpdate,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    require_password(current, payload.current_password)
    current.password_hash = hash_password(payload.new_password)
    db.commit()
    return Response(status_code=204)


@router.delete("/me", status_code=204)
def remove_account(
    payload: schemas.PasswordConfirmation,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    require_password(current, payload.current_password)
    db.delete(current)
    db.commit()
    return Response(status_code=204)
