from sqlalchemy import Column,Integer,String,Date
from backend.database import Base

class Etudiant(Base):
    __tablename__="etudiants"

    id=Column(Integer,primary_key=True,index=True)
    nom=Column(String,unique=True,index=True)
    email=Column(String,unique=True,index=True,nullable=False)
    mot_de_passe=Column(String,nullable=False)
    date_inscription=Column(Date)