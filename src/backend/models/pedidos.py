from itertools import count
from pydantic import BaseModel, Field

contador = count(start=1)

class Pedidos(BaseModel):
    id: int = Field(default_factory= lambda: next(contador))
    #usuario: Usuario 
    #produto: Produto
    quantidade: int
    entrega: bool
    endereco: str
    observacoes: str | None = 'Sem observações!'
