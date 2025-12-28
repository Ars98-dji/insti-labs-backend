from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base

class Laboratory(Base):
    """Modèle pour les laboratoires techniques"""
    __tablename__ = "laboratories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    location = Column(String(255), nullable=True)  # Localisation physique
    capacity = Column(Integer, nullable=True)  # Capacité d'accueil
    image_url = Column(String(500), nullable=True)  # URL de l'image principale
    
    # Clé étrangère vers Department
    department_id = Column(Integer, ForeignKey("departments.id", ondelete="CASCADE"), nullable=False)
    
    # Clé étrangère vers User (Chef de labo)
    chief_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    
    # Timestamps automatiques
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relations
    department = relationship("Department", back_populates="laboratories")
    chief = relationship("User", back_populates="laboratories_managed")
    equipments = relationship("Equipment", back_populates="laboratory", cascade="all, delete-orphan")
    images = relationship("LaboratoryImage", back_populates="laboratory", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Laboratory(id={self.id}, name='{self.name}', department_id={self.department_id})>"