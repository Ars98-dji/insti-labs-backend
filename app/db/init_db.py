from sqlalchemy.orm import Session
from app.core.security import get_password_hash
from app.models.user import User, UserRole
from app.models.department import Department
from app.models.laboratory import Laboratory
from app.db.session import Base, engine

def init_db(db: Session) -> None:
    """
    Initialiser la base de données avec des données de démarrage
    """
    # Créer toutes les tables
    Base.metadata.create_all(bind=engine)
    
    # Vérifier si un super admin existe déjà
    super_admin = db.query(User).filter(User.is_superuser == True).first()
    
    if not super_admin:
        # Créer un super admin par défaut
        super_admin = User(
            email="admin@insti.bj",
            username="admin",
            full_name="Super Administrateur",
            hashed_password=get_password_hash("admin123"),  # À CHANGER EN PRODUCTION!
            role=UserRole.SUPER_ADMIN,
            is_superuser=True,
            is_active=True
        )
        db.add(super_admin)
        print("✅ Super admin créé: admin@insti.bj / admin123")
    
    # Créer les départements de base s'ils n'existent pas
    departments_data = [
        {"name": "Génie Civil", "code": "GC", "description": "Formation en génie civil et construction"},
        {"name": "Génie Électrique et Informatique", "code": "GEI", "description": "Formation en électricité, électronique et informatique"},
        {"name": "Génie Mécanique et Productique", "code": "GMP", "description": "Formation en mécanique et production"},
        {"name": "Génie Énergétique", "code": "GEN", "description": "Formation en énergies et systèmes énergétiques"},
        {"name": "Maintenance des Systèmes", "code": "MS", "description": "Formation en maintenance industrielle"}
    ]
    
    for dept_data in departments_data:
        existing = db.query(Department).filter(Department.code == dept_data["code"]).first()
        if not existing:
            dept = Department(**dept_data)
            db.add(dept)
            print(f"✅ Département créé: {dept_data['name']}")
    
    db.commit()
    print("🎉 Base de données initialisée avec succès!")

if __name__ == "__main__":
    from app.db.session import SessionLocal
    db = SessionLocal()
    try:
        init_db(db)
    finally:
        db.close()