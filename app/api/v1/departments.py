from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from app.api.deps import get_current_active_admin

router = APIRouter()

@router.get("/", response_model=List[DepartmentResponse])
def get_all_departments(db: Session = Depends(get_db)):
    """
    Récupérer tous les départements (PUBLIC)
    """
    departments = db.query(Department).all()
    
    # Ajouter le nombre de laboratoires pour chaque département
    result = []
    for dept in departments:
        dept_dict = {
            "id": dept.id,
            "name": dept.name,
            "code": dept.code,
            "description": dept.description,
            "laboratories_count": len(dept.laboratories)
        }
        result.append(DepartmentResponse(**dept_dict))
    
    return result

@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    """
    Récupérer un département spécifique par son ID (PUBLIC)
    """
    department = db.query(Department).filter(Department.id == department_id).first()
    
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Département non trouvé"
        )
    
    return DepartmentResponse(
        id=department.id,
        name=department.name,
        code=department.code,
        description=department.description,
        laboratories_count=len(department.laboratories)
    )

@router.post("/", response_model=DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Créer un nouveau département (ADMIN uniquement)
    """
    # Vérifier si le code existe déjà
    existing = db.query(Department).filter(Department.code == department_data.code).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Un département avec ce code existe déjà"
        )
    
    new_department = Department(**department_data.model_dump())
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    
    return DepartmentResponse(
        id=new_department.id,
        name=new_department.name,
        code=new_department.code,
        description=new_department.description,
        laboratories_count=0
    )

@router.put("/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    department_data: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Mettre à jour un département (ADMIN uniquement)
    """
    department = db.query(Department).filter(Department.id == department_id).first()
    
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Département non trouvé"
        )
    
    # Mettre à jour uniquement les champs fournis
    update_data = department_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(department, field, value)
    
    db.commit()
    db.refresh(department)
    
    return DepartmentResponse(
        id=department.id,
        name=department.name,
        code=department.code,
        description=department.description,
        laboratories_count=len(department.laboratories)
    )

@router.delete("/{department_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_admin)
):
    """
    Supprimer un département (ADMIN uniquement)
    """
    department = db.query(Department).filter(Department.id == department_id).first()
    
    if not department:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Département non trouvé"
        )
    
    db.delete(department)
    db.commit()
    
    return None