from pydantic import BaseModel, Field

class Pedidos(BaseModel):
    id: int
    #usuario: Usuario 
    #produto: Produto
    quantidade: int = Field(gt=0)
    entrega: bool
    endereco: str
    observacoes: str | None = 'Sem observações!'
