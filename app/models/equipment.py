from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Enum, Date
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.db.session import Base

class EquipmentStatus(str, enum.Enum):
    """Énumération pour l'état des équipements"""
    EXCELLENT = "excellent"
    BON = "bon"
    MOYEN = "moyen"
    MAUVAIS = "mauvais"
    HORS_SERVICE = "hors_service"

class Equipment(Base):
    """Modèle pour les équipements des laboratoires"""
    __tablename__ = "equipments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    specifications = Column(Text, nullable=True)  # Caractéristiques techniques
    model = Column(String(100), nullable=True)
    manufacturer = Column(String(100), nullable=True)  # Fabricant
    serial_number = Column(String(100), nullable=True, unique=True)
    
    # État et disponibilité
    status = Column(Enum(EquipmentStatus), default=EquipmentStatus.BON)
    quantity = Column(Integer, default=1)
    
    # Dates
    acquisition_date = Column(Date, nullable=True)
    last_maintenance_date = Column(Date, nullable=True)
    
    # Image
    image_url = Column(String(500), nullable=True)
    
    # Clé étrangère vers Laboratory
    laboratory_id = Column(Integer, ForeignKey("laboratories.id", ondelete="CASCADE"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relation
    laboratory = relationship("Laboratory", back_populates="equipments")
    
    def __repr__(self):
        return f"<Equipment(id={self.id}, name='{self.name}', status={self.status})>"