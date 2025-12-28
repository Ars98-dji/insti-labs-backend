from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.db.session import Base

class UserRole(str, enum.Enum):
    """Énumération pour les rôles utilisateurs"""
    SUPER_ADMIN = "super_admin"
    ADMIN = "admin"
    CHEF_LABO = "chef_labo"

class User(Base):
    """Modèle pour les utilisateurs administrateurs"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    
    # Informations personnelles
    full_name = Column(String(200), nullable=False)
    phone = Column(String(20), nullable=True)
    
    # Rôle et statut
    role = Column(Enum(UserRole), default=UserRole.ADMIN)
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True), nullable=True)
    
    # Relation inverse avec Laboratory (pour les chefs de labo)
    laboratories_managed = relationship("Laboratory", back_populates="chief")
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role={self.role})>"