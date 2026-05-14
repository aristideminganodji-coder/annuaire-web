from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional
from datetime import datetime
import re

# ============ SCHÉMA DE BASE ============
class EtudiantDeBase(BaseModel):
    """Schéma de base pour un étudiant"""
    
    nom: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Nom de famille de l'étudiant",
        example="NDONGO",
        title="Nom"
    )
    
    prenom: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Prénom de l'étudiant",
        example="Jean-Paul",
        title="Prénom"
    )
    
    email: EmailStr = Field(
        ...,
        description="Email de l'étudiant (servira d'identifiant)",
        example="jeanpaul.ndongo@univ-cm.org",
        title="Email académique"
    )
    
    telephone: Optional[str] = Field(
        None,
        min_length=9,
        max_length=20,
        description="Numéro de téléphone (optionnel)",
        example="697123456",
        title="Téléphone"
    )
    
    ecole: Optional[str] = Field(
        None,
        min_length=2,
        max_length=200,
        description="Établissement scolaire/universitaire",
        example="Université de Yaoundé I",
        title="École"
    )
    
    filiere: Optional[str] = Field(
        None,
        min_length=2,
        max_length=150,
        description="Filière d'étude",
        example="Informatique de Gestion",
        title="Filière"
    )
    
    niveau: Optional[str] = Field(
        None,
        min_length=1,
        max_length=50,
        description="Niveau d'étude (L1, L2, M1, etc.)",
        example="Master 1",
        title="Niveau"
    )

# ============ SCHÉMA POUR CRÉATION ============
class EtudiantCreate(EtudiantDeBase):
    """Schéma pour la CRÉATION d'un étudiant (avec mot de passe)"""
    
    mot_de_passe: str = Field(
        ...,
        min_length=6,
        max_length=100,
        description="Mot de passe (minimum 6 caractères)",
        example="MonPass123",
        title="Mot de passe"
    )
    
    # Validation du mot de passe
    @field_validator('mot_de_passe')
    def valider_mot_de_passe(cls, v):
        if len(v) < 6:
            raise ValueError('Le mot de passe doit contenir au moins 6 caractères')
        if not any(char.isdigit() for char in v):
            raise ValueError('Le mot de passe doit contenir au moins un chiffre')
        if not any(char.isalpha() for char in v):
            raise ValueError('Le mot de passe doit contenir au moins une lettre')
        return v
    
    # Validation de l'email (domaine académique optionnel)
    @field_validator('email')
    def valider_email_academique(cls, v):
        # Optionnel : vérifier que l'email vient d'un domaine académique
        domaines_academiques = ['.edu', '.ac.', '@univ-', '@ies-']
        if not any(domaine in v for domaine in domaines_academiques):
            # Ce n'est pas une erreur bloquante, juste un avertissement
            # On peut accepter tous les emails
            pass
        return v
    
    # Validation du téléphone (si fourni)
    @field_validator('telephone')
    def valider_telephone(cls, v):
        if v is not None:
            if not re.match(r'^(6|7|2[0-9]|69)[0-9]{6,7}$', v):
                raise ValueError('Numéro de téléphone invalide')
        return v

# ============ SCHÉMA POUR CONNEXION ============
class EtudiantLogin(BaseModel):
    """Schéma pour l'authentification d'un étudiant"""
    
    email: EmailStr = Field(
        ...,
        description="Email de l'étudiant",
        example="jeanpaul.ndongo@univ-cm.org"
    )
    
    mot_de_passe: str = Field(
        ...,
        min_length=6,
        description="Mot de passe",
        example="MonPass123"
    )

# ============ SCHÉMA POUR MISE À JOUR ============
class EtudiantUpdate(BaseModel):
    """Schéma pour la MISE À JOUR (tous champs optionnels)"""
    
    nom: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100,
        description="Nouveau nom"
    )
    
    prenom: Optional[str] = Field(
        None,
        min_length=2,
        max_length=100,
        description="Nouveau prénom"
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
    
    ecole: Optional[str] = Field(
        None,
        min_length=2,
        max_length=200,
        description="Nouvelle école"
    )
    
    filiere: Optional[str] = Field(
        None,
        min_length=2,
        max_length=150,
        description="Nouvelle filière"
    )
    
    niveau: Optional[str] = Field(
        None,
        min_length=1,
        max_length=50,
        description="Nouveau niveau"
    )
    
    mot_de_passe: Optional[str] = Field(
        None,
        min_length=6,
        max_length=100,
        description="Nouveau mot de passe"
    )
    
    est_verifie: Optional[bool] = Field(
        None,
        description="Statut de vérification (admin uniquement)"
    )
    
    class Config:
        from_attributes = True

# ============ SCHÉMA POUR RÉPONSE API (SORTIE) ============
class EtudiantDeSortie(BaseModel):
    """Schéma pour la SORTIE/RÉPONSE API (sans mot de passe)"""
    
    id: int = Field(..., description="Identifiant unique", example=1)
    nom: str = Field(..., description="Nom de l'étudiant", example="NDONGO")
    prenom: str = Field(..., description="Prénom de l'étudiant", example="Jean-Paul")
    email: EmailStr = Field(..., description="Email de l'étudiant")
    telephone: Optional[str] = Field(None, description="Numéro de téléphone")
    ecole: Optional[str] = Field(None, description="Établissement")
    filiere: Optional[str] = Field(None, description="Filière d'étude")
    niveau: Optional[str] = Field(None, description="Niveau d'étude")
    est_verifie: bool = Field(False, description="Si l'étudiant est vérifié")
    date_inscription: datetime = Field(..., description="Date d'inscription")
    created_at: Optional[datetime] = Field(None, description="Date de création")
    
    class Config:
        from_attributes = True  # Permet la conversion SQLAlchemy -> Pydantic

# ============ SCHÉMA POUR LISTE (VERSION LÉGÈRE) ============
class EtudiantListeDeSortie(BaseModel):
    """Schéma pour la LISTE (version légère)"""
    
    id: int = Field(..., description="ID de l'étudiant")
    nom: str = Field(..., description="Nom")
    prenom: str = Field(..., description="Prénom")
    email: EmailStr = Field(..., description="Email")
    filiere: Optional[str] = Field(None, description="Filière")
    est_verifie: bool = Field(False, description="Statut de vérification")
    
    class Config:
        from_attributes = True

# ============ SCHÉMA POUR PROFIL COMPLET ============
class EtudiantProfil(EtudiantDeSortie):
    """Schéma pour le profil complet d'un étudiant (informations supplémentaires)"""
    
    statut_compte: str = Field(
        "actif",
        description="Statut du compte (actif/inactif)"
    )
    derniere_connexion: Optional[datetime] = Field(
        None,
        description="Date de dernière connexion"
    )
    
    class Config:
        from_attributes = True

# ============ SCHÉMA POUR INSCRIPTION À UNE OFFRE ============
class EtudiantCandidature(BaseModel):
    """Schéma pour la candidature d'un étudiant à une opportunité"""
    
    annuaire_id: int = Field(
        ...,
        gt=0,
        description="ID de l'annuaire/opportunité",
        example=5
    )
    
    message: Optional[str] = Field(
        None,
        max_length=1000,
        description="Message personnalisé pour l'entreprise",
        example="Je suis très intéressé par cette opportunité..."
    )
    
    cv_url: Optional[str] = Field(
        None,
        max_length=500,
        description="URL du CV de l'étudiant",
        example="https://monsite.com/cv_jeanpaul.pdf"
    )

# ============ SCHÉMA POUR RÉPONSE CANDIDATURE ============
class CandidatureDeSortie(BaseModel):
    """Schéma pour la réponse d'une candidature"""
    
    id: int
    etudiant_id: int
    annuaire_id: int
    message: Optional[str] = None
    cv_url: Optional[str] = None
    statut: str = Field("en_attente", description="Statut de la candidature")
    date_candidature: datetime
    
    class Config:
        from_attributes = True