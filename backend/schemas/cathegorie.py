from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class CategorieDeBase(BaseModel):
    """Schéma de base pour une catégorie"""
    nom: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Nom de la catégorie",
        example="Informatique",
        title="Nom de la catégorie"
    )
    description: Optional[str] = Field(
        None,
        max_length=500,
        description="Description détaillée de la catégorie (optionnel)",
        example="Toutes les entreprises du secteur informatique",
        title="Description"
    )

class CategorieCreate(CategorieDeBase):
    """Schéma pour la CRÉATION d'une catégorie"""
    # Hérite de CategorieDeBase, pas de champs supplémentaires nécessaires
    pass

class CategorieUpdate(BaseModel):
    """Schéma pour la MISE À JOUR d'une catégorie (tous champs optionnels)"""
    nom: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100,
        description="Nouveau nom de la catégorie",
        example="Développement Web"
    )
    description: Optional[str] = Field(
        None,
        max_length=500,
        description="Nouvelle description",
        example="Spécialisé dans le développement web et applications"
    )
    
    class Config:
        from_attributes = True  # Pour ORM mode

class CategorieDeSortie(BaseModel):
    """Schéma pour la SORTIE/RÉPONSE API d'une catégorie"""
    id: int = Field(
        ...,
        description="Identifiant unique de la catégorie",
        example=1,
        gt=0
    )
    nom: str = Field(
        ...,
        description="Nom de la catégorie",
        example="Informatique"
    )
    description: Optional[str] = Field(
        None,
        description="Description de la catégorie",
        example="Toutes les entreprises du secteur informatique"
    )
    created_at: Optional[datetime] = Field(
        None,
        description="Date de création",
        example="2024-01-15T10:30:00"
    )
    
    class Config:
        from_attributes = True  # Permet la conversion SQLAlchemy -> Pydantic