from sqlalchemy import select
from sqlalchemy.orm import Session

from src.backend.infra.models.produtosModel import Produtos

def __init__(self, session: Session):
    self.session = session

def cadastrar(self, produto: Produtos) -> Produtos:
    self.session.add(produto)
    self.session.flush
    self.session.refresh
    self.session.commit()

def listar(self) -> list[Produtos]:
    stmt = select(Produtos)

    return list(self.session.scalars(stmt).all())

def listar_id(self,id_produto: int) -> Produtos:
    stmt = select(Produtos).where(Produtos.id == id_produto)

    return self.session.scalars(stmt).first()

def deletar(self, id_produto: int) -> None:
    self.session.delete(id_produto)
    self.session.commit()
