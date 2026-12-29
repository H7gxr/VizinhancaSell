from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean
from src.backend.infra.sqlalchemy.database import Base
from typing import Optional

class Pedidos(Base):

    __tablename__ = "pedidos"

    id: Mapped[int] = mapped_column(primary_key=True)
    quantidade: Mapped[int]
    entrega: Mapped[bool] = mapped_column(Boolean, default=True)
    endereço: Mapped[str] = mapped_column(String(100))
    Observação: Mapped[Optional[str]] 