from itertools import count
from pydantic import BaseModel, Field

contador = count(start=1)

class Produtos(BaseModel):
    id: int = Field(default_factory= lambda: next(contador))
    nome: str
    detalhe: str
    preco: float
    disponivel: bool