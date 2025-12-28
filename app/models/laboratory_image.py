from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.session import Base

class LaboratoryImage(Base):
    """Modèle pour les images des laboratoires"""
    __tablename__ = "laboratory_images"
    
    id = Column(Integer, primary_key=True, index=True)
    image_url = Column(String(500), nullable=False)
    caption = Column(String(255), nullable=True)  # Légende de l'image
    
    # Clé étrangère vers Laboratory
    laboratory_id = Column(Integer, ForeignKey("laboratories.id", ondelete="CASCADE"), nullable=False)
    
    # Timestamp
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relation
    laboratory = relationship("Laboratory", back_populates="images")
    
    def __repr__(self):
        return f"<LaboratoryImage(id={self.id}, laboratory_id={self.laboratory_id})>"