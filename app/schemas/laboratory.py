from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# Schéma de base
class LaboratoryBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=200)
    description: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = Field(None, ge=1)
    image_url: Optional[str] = None
    department_id: int
    chief_id: Optional[int] = None

# Schéma pour la création
class LaboratoryCreate(LaboratoryBase):
    pass

# Schéma pour la mise à jour (tous les champs optionnels)
class LaboratoryUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=3, max_length=200)
    description: Optional[str] = None
    location: Optional[str] = None
    capacity: Optional[int] = Field(None, ge=1)
    image_url: Optional[str] = None
    department_id: Optional[int] = None
    chief_id: Optional[int] = None

# Schéma pour les images
class LaboratoryImageSchema(BaseModel):
    id: int
    image_url: str
    caption: Optional[str] = None
    uploaded_at: datetime
    
    class Config:
        from_attributes = True

# Schéma de réponse (lecture depuis la DB)
class LaboratoryResponse(LaboratoryBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    # Relations (optionnel, à charger avec joinedload)
    images: Optional[List[LaboratoryImageSchema]] = []
    
    class Config:
        from_attributes = True  # Pour SQLAlchemy

# Schéma détaillé avec toutes les relations
class LaboratoryDetailed(LaboratoryResponse):
    department_name: Optional[str] = None
    chief_name: Optional[str] = None
    equipments_count: int = 0
    
    class Config:
        from_attributes = True