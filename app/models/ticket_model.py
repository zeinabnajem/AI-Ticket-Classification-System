from sqlalchemy import Column, Integer, String
from app.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String,  nullable=False)
    category = Column(String, nullable=False)