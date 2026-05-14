from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional
from datetime import datetime
import re
from annuaire import AnnuaireListeDeSortie

# ============ SCHÉMA DE BASE ============
class EntrepriseDeBase(BaseModel):
    """Schéma de base pour une entreprise"""
    
    nom: str = Field(
        ...,
        min_length=2,
        max_length=200,
        description="Nom de l'entreprise",
        example="Tech Solutions SARL",
        title="Nom de l'entreprise"
    )
    
    email: EmailStr = Field(
        ...,
        description="Email de l'entreprise (servira d'identifiant)",
        example="contact@techsolutions.com",
        title="Email professionnel"
    )
    
    telephone: str = Field(
        ...,
        min_length=9,
        max_length=20,
        description="Numéro de téléphone",
        example="691234567",
        title="Téléphone"
    )
    
    site_web: Optional[str] = Field(
        None,
        max_length=255,
        description="Site web de l'entreprise (optionnel)",
        example="https://www.techsolutions.com",
        title="Site web"
    )
    
    ville: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Ville où se trouve l'entreprise",
        example="Yaoundé",
        title="Ville"
    )
    
    categorie_id: int = Field(
        ...,
        gt=0,
        description="ID de la catégorie d'activité",
        example=1,
        title="Catégorie"
    )

# ============ SCHÉMA POUR CRÉATION ============
class EntrepriseCreate(EntrepriseDeBase):
    """Schéma pour la CRÉATION d'une entreprise (avec mot de passe)"""
    
    mot_de_passe: str = Field(
        ...,
        min_length=6,
        max_length=100,
        description="Mot de passe (minimum 6 caractères)",
        example="monSuperMotDePasse123",
        title="Mot de passe"
    )
    
    # Validation du mot de passe (optionnel mais recommandé)
    @field_validator('mot_de_passe')
    def valider_mot_de_passe(cls, v):
        if len(v) < 6:
            raise ValueError('Le mot de passe doit contenir au moins 6 caractères')
        if not any(char.isdigit() for char in v):
            raise ValueError('Le mot de passe doit contenir au moins un chiffre')
        if not any(char.isalpha() for char in v):
            raise ValueError('Le mot de passe doit contenir au moins une lettre')
        return v
    
    # Validation du téléphone (exemple pour le Cameroun)
    @field_validator('telephone')
    def valider_telephone(cls, v):
        if not re.match(r'^(6|7|2[0-9]|69)[0-9]{6,7}$', v):
            raise ValueError('Numéro de téléphone invalide')
        return v

# ============ SCHÉMA POUR CONNEXION ============
class EntrepriseLogin(BaseModel):
    """Schéma pour l'authentification d'une entreprise"""
    
    email: EmailStr = Field(
        ...,
        description="Email de l'entreprise",
        example="contact@techsolutions.com"
    )
    
    mot_de_passe: str = Field(
        ...,
        min_length=6,
        description="Mot de passe",
        example="monSuperMotDePasse123"
    )

# ============ SCHÉMA POUR MISE À JOUR ============
class EntrepriseUpdate(BaseModel):
    """Schéma pour la MISE À JOUR (tous champs optionnels)"""
    
    nom: Optional[str] = Field(
        None,
        min_length=2,
        max_length=200,
        description="Nouveau nom de l'entreprise"
    )
    
    email: Optional[EmailStr] = Field(
        None,
        description="Nouvel email"
    )
    
    telephone: Optional[str] = Field(
        None,
        min_length=9,
        max_length=20,
        description="Nouveau numéro de téléphone"
    )
    
    site_web: Optional[str] = Field(
        None,
        max_length=255,
        description="Nouveau site web"
    )
    
    ville: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100,
        description="Nouvelle ville"
    )
    
    categorie_id: Optional[int] = Field(
        None,
        gt=0,
        description="Nouvel ID de catégorie"
    )
    
    mot_de_passe: Optional[str] = Field(
        None,
        min_length=6,
        max_length=100,
        description="Nouveau mot de passe (optionnel)"
    )
    
    est_validee: Optional[bool] = Field(
        None,
        description="Statut de validation (admin uniquement)"
    )
    
    class Config:
        from_attributes = True

# ============ SCHÉMA POUR RÉPONSE API (SORTIE) ============
class EntrepriseDeSortie(BaseModel):
    """Schéma pour la SORTIE/RÉPONSE API (sans mot de passe)"""
    
    id: int = Field(..., description="Identifiant unique", example=1)
    nom: str = Field(..., description="Nom de l'entreprise", example="Tech Solutions SARL")
    email: EmailStr = Field(..., description="Email de l'entreprise")
    telephone: str = Field(..., description="Numéro de téléphone")
    site_web: Optional[str] = Field(None, description="Site web")
    ville: str = Field(..., description="Ville")
    categorie_id: int = Field(..., description="ID de la catégorie")
    est_validee: bool = Field(False, description="Si l'entreprise est validée par l'admin")
    date_inscription: datetime = Field(..., description="Date d'inscription")
    created_at: Optional[datetime] = Field(None, description="Date de création")
    updated_at: Optional[datetime] = Field(None, description="Date de dernière modification")
    
    class Config:
        from_attributes = True  # Permet la conversion SQLAlchemy -> Pydantic

# ============ SCHÉMA POUR LISTE (VERSION LÉGÈRE) ============
class EntrepriseListeDeSortie(BaseModel):
    """Schéma pour la LISTE (version légère)"""
    
    id: int = Field(..., description="ID de l'entreprise")
    nom: str = Field(..., description="Nom de l'entreprise")
    ville: str = Field(..., description="Ville")
    email: EmailStr = Field(..., description="Email")
    est_validee: bool = Field(False, description="Statut de validation")
    
    class Config:
        from_attributes = True

# ============ SCHÉMA POUR TOKEN JWT ============
class Token(BaseModel):
    """Schéma pour le token d'authentification"""
    
    access_token: str = Field(..., description="Token JWT")
    token_type: str = Field("bearer", description="Type de token")
    
class TokenData(BaseModel):
    """Schéma pour les données contenues dans le token"""
    
    email: Optional[str] = Field(None, description="Email de l'utilisateur")
    role: Optional[str] = Field(None, description="Rôle (entreprise/étudiant/admin)")

# ============ SCHÉMA AVEC RELATIONS ============
class EntrepriseAvecAnnuaires(EntrepriseDeSortie):
    """Schéma pour une entreprise AVEC ses annuaires"""
    
    annuaires: list['AnnuaireListeDeSortie'] = Field(
        default=[],
        description="Liste des annuaires de l'entreprise"
    )
    
    class Config:
        from_attributes = True