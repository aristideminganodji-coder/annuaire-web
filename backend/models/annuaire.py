from sqlalchemy import Column,Integer,String,ForeignKey,Text
from sqlalchemy.orm import relationship
from backend.database import Base

class Annuaire(Base):
    __tablename__="annuaires"

    id=Column(Integer,primary_key=True,index=True)
    entreprise_id=Column(Integer,ForeignKey("entreprises.id"))
    logo=Column(String(500),nullable=True)
    conctact=Column(String(50),nullable=False)
    activite=Column(String(200),nullable=False)
    localisation=Column(String(255),nullable=False)
    description=Column(Text,nullable=True)
    opportunite=Column(Text,nullable=True)

    #Relations
    entreprise=relationship("Entreprise",back_populates="annuaires")