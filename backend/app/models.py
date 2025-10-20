from sqlalchemy import Column, Integer, String, Text
from app.db import Base
from pgvector.sqlalchemy import Vector

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    file_name = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    embedding = Column(Vector(1536))  # 1536-dim OpenAI embeddings
