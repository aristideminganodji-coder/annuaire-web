from pydantic import BaseModel, Field, field_validator
from typing import Optional
import re

class AnnuaireDeBase(BaseModel):
    """Schéma de base pour un annuaire"""
    logo: Optional[str] = Field(None, max_length=500, description="URL du logo")
    contact: str = Field(..., min_length=9, max_length=50, description="Numéro de téléphone")
    activite: str = Field(..., min_length=3, max_length=200, description="Activité de l'entreprise")
    localisation: str = Field(..., min_length=2, max_length=255, description="Adresse/Ville")
    description: Optional[str] = Field(None, max_length=1000, description="Description détaillée")
    opportunites: Optional[str] = Field(None, max_length=1000, description="Opportunités offertes")
    
    # Validation personnalisée pour le numéro de téléphone
    @field_validator('contact')
    def valider_telephone(cls, v):
        if not re.match(r'^[0-9+\-\s]{9,}$', v):
            raise ValueError('Format de téléphone invalide')
        return v

class AnnuaireCreate(AnnuaireDeBase):
    """Schéma pour la CRÉATION d'un annuaire"""
    entreprise_id: int = Field(..., gt=0, description="ID de l'entreprise propriétaire")

class AnnuaireUpdate(BaseModel):
    """Schéma pour la MISE À JOUR (tous champs optionnels)"""
    logo: Optional[str] = Field(None, max_length=500)
    contact: Optional[str] = Field(None, min_length=9, max_length=50)
    activite: Optional[str] = Field(None, min_length=3, max_length=200)
    localisation: Optional[str] = Field(None, min_length=2, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    opportunites: Optional[str] = Field(None, max_length=1000)
    
    class Config:
        from_attributes = True

class AnnuaireDeSortie(BaseModel):
    """Schéma pour la SORTIE/RÉPONSE API"""
    id: int
    logo: Optional[str] = None
    contact: str
    activite: str
    localisation: str
    description: Optional[str] = None
    opportunites: Optional[str] = None
    entreprise_id: int
    
    class Config:
        from_attributes = True  # Permet de convertir SQLAlchemy -> Pydantic

class AnnuaireListeDeSortie(BaseModel):
    """Schéma pour la LISTE (version légère)"""
    id: int
    activite: str
    localisation: str
    logo: Optional[str] = None
    
    class Config:
        from_attributes = True