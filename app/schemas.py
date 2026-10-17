from pydantic import BaseModel, EmailStr, Field
from typing import Dict

# ---------- Auth ----------
class UserRegister(BaseModel):
    email: EmailStr
    username: str = Field(min_length=2, max_length=50)
    password: str = Field(min_length=6, max_length=128)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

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
    gender: str
    equipped: Dict[str, int]       # { "<category_id>": <item_id> }

class CharacterOut(BaseModel):
    id: int
    user_id: int
    gender: str
    equipped: Dict[str, int]
    class Config:
        from_attributes = True