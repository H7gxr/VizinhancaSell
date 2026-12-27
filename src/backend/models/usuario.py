from itertools import count
from pydantic import BaseModel, Field

contador = count(start=1)

class Usuario(BaseModel):
    id: int = Field(default_factory= lambda: next(contador))
    nome: str
    telefone: str
