from pydantic import BaseModel, Field
from typing import Optional

# Schéma de base
class DepartmentBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=200)
    code: str = Field(..., min_length=2, max_length=50)
    description: Optional[str] = None

# Schéma pour la création
class DepartmentCreate(DepartmentBase):
    pass

# Schéma pour la mise à jour
class DepartmentUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=200)
    code: Optional[str] = Field(None, min_length=2, max_length=50)
    description: Optional[str] = None

# Schéma de réponse
class DepartmentResponse(DepartmentBase):
    id: int
    laboratories_count: int = 0  # Nombre de laboratoires
    
    class Config:
        from_attributes = True