from sqlalchemy import Column, Integer, String, Text
from app.db.database import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    role = Column(String(100))
    prompt = Column(Text)
