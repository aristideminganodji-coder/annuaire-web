from sqlalchemy import Boolean,Column,Integer,String,ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base

class Entreprise(Base):
    __tablename__="entreprises"

    id=Column(Integer,primary_key=True,index=True)
    nom=Column(String,unique=True,index=True)
    email=Column(String,unique=True,index=True,nullable=False)
    mot_de_passe=Column(String,nullable=False)
    telephone=Column(Integer,nullable=False)
    site_web=Column(String,nullable=False)
    ville=Column(String,nullable=False)
    cathegorie_id=Column(Integer,ForeignKey("cathegories.id"))
    est_valide=Column(Boolean,default=False)

    # relation
    cathregorie=relationship("Cathegorie",back_populates="entreprises")
    annuaires=relationship("Annuaire",back_populates="entreprise")