from sqlalchemy import Column, Integer, String, Text, JSON
from pydantic import BaseModel, ConfigDict
from database import Base

class TreatmentDB(Base):
    __tablename__ = "treatments"
    id = Column(Integer, primary_key=True)
    slug = Column(String, unique=True, index=True)
    name = Column(String)
    category = Column(String)
    tagline = Column(Text)
    description = Column(Text)
    objective = Column(Text)
    technology = Column(Text)
    benefits = Column(JSON, default=list)
    indications = Column(Text)
    considerations = Column(Text)
    faq = Column(JSON, default=list)
    image = Column(String)

class LeadDB(Base):
    __tablename__ = "leads"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    phone = Column(String)
    treatment_interest = Column(String)
    message = Column(Text)

class Treatment(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int; slug: str; name: str; category: str; tagline: str
    description: str; objective: str; technology: str
    benefits: list; indications: str; considerations: str; faq: list; image: str

class LeadCreate(BaseModel):
    name: str; email: str; phone: str
    treatment_interest: str; message: str
