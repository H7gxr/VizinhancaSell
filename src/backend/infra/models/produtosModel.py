from sqlalchemy.orm import Mapped, mapped_column
from src.backend.infra.sqlalchemy.database import Base

class Produtos(Base):

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] 
    detalhe: Mapped[str | None]
    preco: Mapped[float]
    disponivel: Mapped[bool] = mapped_column(default=True)