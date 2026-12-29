from pydantic import BaseModel

class Produtos(BaseModel):
    id: int 
    nome: str
    detalhe: str
    preco: float
    disponivel: bool