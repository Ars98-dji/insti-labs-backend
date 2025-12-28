from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from app.models.user import UserRole

# Schéma de base
class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: str = Field(..., min_length=3, max_length=200)
    phone: Optional[str] = None
    role: UserRole = UserRole.ADMIN

# Schéma pour la création
class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

# Schéma pour la mise à jour
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    username: Optional[str] = Field(None, min_length=3, max_length=100)
    full_name: Optional[str] = Field(None, min_length=3, max_length=200)
    phone: Optional[str] = None
    role: Optional[UserRole] = None
    password: Optional[str] = Field(None, min_length=6)
    is_active: Optional[bool] = None

# Schéma de réponse (sans le mot de passe!)
class UserResponse(UserBase):
    id: int
    is_active: bool
    is_superuser: bool
    created_at: datetime
    last_login: Optional[datetime] = None
    
    class Config:
        from_attributes = True

# Schéma pour le login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Schéma pour le token
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None