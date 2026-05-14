from sqlalchemy import Column,Integer,String,Text
from sqlalchemy.orm import relationship
from backend.database import Base

class Cathegorie(Base):
    __tablename__="cathegories"

    id=Column(Integer,primary_key=True,index=True)
    nom=Column(String,unique=True)
    description=Column(Text,nullable=False)

    # relation
    entreprises=relationship("Entreprise",back_populates="cathregorie")