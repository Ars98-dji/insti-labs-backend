from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from typing import List, Optional
from app.db.session import get_db
from app.models.laboratory import Laboratory
from app.models.department import Department
from app.schemas.laboratory import LaboratoryCreate, LaboratoryUpdate, LaboratoryResponse, LaboratoryDetailed
from app.api.deps import get_current_active_admin

router = APIRouter()

@router.get("/", response_model=List[LaboratoryDetailed])
def get_all_laboratories(
    department_id: Optional[int] = Query(None, description="Filtrer par département"),
    db: Session = Depends(get_db)
):
    """
    Récupérer tous les laboratoires (PUBLIC)
    
    - Peut être filtré par département avec le paramètre ?department_id=X
    """
    query = db.query(Laboratory).options(
        joinedload(Laboratory.department),
        joinedload(Laboratory.chief),
        joinedload(Laboratory.equipments)
    )
    
    # Filtrer par département si spécifié
    if department_id:
        query = query.filter(Laboratory.department_id == department_id)
    
    laboratories = query.all()
    
    # Construire la réponse avec les informations détaillées
    result = []
    for lab in laboratories:
        lab_dict = {
            "id": lab.id,
            "name": lab.name,
            "description": lab.description,
            "location": lab.location,
            "capacity": lab.capacity,
            "image_url": lab.image_url,
            "department_id": lab.department_id,
            "chief_id": lab.chief_id,
            "created_at": lab.created_at,
            "updated_at": lab.updated_at,
            "department_name": lab.department.name if lab.department else None,
            "chief_name": lab.chief.full_name if lab.chief else None,
            "equipments_count": len(lab.equipments),
            "images": []
        }
        result.append(LaboratoryDetailed(**lab_dict))
    
    return result

@router.get("/{laboratory_id}", response_model=LaboratoryDetailed)
def get_laboratory(laboratory_id: int, db: Session = Depends(get_db)):
    """
    Récupérer un laboratoire spécifique par son ID (PUBLIC)
    """
    laboratory = db.query(Laboratory).options(
        joinedload(Laboratory.department),
        joinedload(Laboratory.chief),
        joinedload(Laboratory.equipments),
        joinedload(Laboratory.images)
    ).filter(Laboratory.id == laboratory_id).first()
    
    if not laboratory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Laboratoire non trouvé"
        )
    
    return LaboratoryDetailed(
        id=laboratory.id,
        name=laboratory.name,
        description=laboratory.description,
        location=laboratory.location,
        capacity=laboratory.capacity,
        image_url=laboratory.image_url,
        department_id=laboratory.department_id,
        chief_id=laboratory.chief_id,
        created_at=laboratory.created_at,
        updated_at=laboratory.updated_at,
        department_name=laboratory.department.name if laboratory.department else None,
        chief_name=laboratory.chief.full_name if laboratory.chief else None,
        equipments_count=len(laboratory.equipments),
        images=[{
            "id": img.id,
            "image_url": img.image_url,
            "caption": img.caption,
            "uploaded_at": img.uploaded_at
        } for img in laboratory.images]
    )

@router.post("/", response_model=LaboratoryResponse, status_code=status.HTTP_201_CREATED)
def create_laboratory(
    laboratory_data: LaboratoryCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Créer un nouveau laboratoire (ADMIN uniquement)
    """
    # Vérifier que le département existe
    department = db.query(Department).filter(Department.id == laboratory_data.department_id).first()
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Département non trouvé"
        )
    
    new_laboratory = Laboratory(**laboratory_data.model_dump())
    db.add(new_laboratory)
    db.commit()
    db.refresh(new_laboratory)
    
    return new_laboratory

@router.put("/{laboratory_id}", response_model=LaboratoryResponse)
def update_laboratory(
    laboratory_id: int,
    laboratory_data: LaboratoryUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Mettre à jour un laboratoire (ADMIN uniquement)
    """
    laboratory = db.query(Laboratory).filter(Laboratory.id == laboratory_id).first()
    
    if not laboratory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Laboratoire non trouvé"
        )
    
    # Mettre à jour uniquement les champs fournis
    update_data = laboratory_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(laboratory, field, value)
    
    db.commit()
    db.refresh(laboratory)
    
    return laboratory

@router.delete("/{laboratory_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_laboratory(
    laboratory_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Supprimer un laboratoire (ADMIN uniquement)
    """
    laboratory = db.query(Laboratory).filter(Laboratory.id == laboratory_id).first()
    
    if not laboratory:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Laboratoire non trouvé"
        )
    
    db.delete(laboratory)
    db.commit()
    
    return None