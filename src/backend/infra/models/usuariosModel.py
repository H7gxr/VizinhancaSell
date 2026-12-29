from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from src.backend.infra.sqlalchemy.database import Base

class Usuario(Base):

    __tablename__ = "usuarios"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str]
    telefone: Mapped[str] = mapped_column(String(11))
    