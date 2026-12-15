from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Dict

# ---------- Auth ----------
class UserRegister(BaseModel):
    email: EmailStr
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=6, max_length=128)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PasswordConfirmation(BaseModel):
    current_password: str = Field(min_length=1, max_length=128)

class ProfileUpdate(PasswordConfirmation):
    email: EmailStr
    username: str = Field(min_length=2, max_length=50)

    @field_validator("username", mode="before")
    @classmethod
    def trim_username(cls, value):
        return value.strip() if isinstance(value, str) else value

class PasswordUpdate(PasswordConfirmation):
    new_password: str = Field(min_length=6, max_length=72)

    @field_validator("new_password")
    @classmethod
    def check_bcrypt_limit(cls, value: str):
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Пароль слишком длинный")
        return value

class UserOut(BaseModel):
    id: int
    email: EmailStr
    username: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut

# ---------- Items ----------
class CategoryOut(BaseModel):
    id: int
    code: str
    class Config:
        from_attributes = True

class ItemOut(BaseModel):
    id: int
    category_id: int
    sprite_url: str
    class Config:
        from_attributes = True

# ---------- Characters ----------
class CharacterSave(BaseModel):
    """Используется и для create, и для update (upsert)."""
    id: int | None = None          # None -> создать нового
    name: str | None = Field(default=None, max_length=80)
    gender: str
    equipped: Dict[str, int]       # { "<category_id>": <item_id> }

    @field_validator("name", mode="before")
    @classmethod
    def trim_name(cls, value):
        return (value.strip() or None) if isinstance(value, str) else value

class CharacterOut(BaseModel):
    id: int
    user_id: int
    name: str | None = None
    gender: str
    equipped: Dict[str, int]
    class Config:
        from_attributes = True