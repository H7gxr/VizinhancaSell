from sqlalchemy import select
from sqlalchemy.orm import Session

from src.backend.infra.models.pedidosModel import Pedidos

class PedidosRepository():

    #metodo INIT
    def __init__(self, session: Session):
        self.session = session

    # Criar Pedido
    def criar_pedido(self, pedido: Pedidos) -> Pedidos:
        self.session.add(pedido)
        self.session.flush
        self.session.refresh
        self.session.commit()

        return pedido

    #Listar todos os pedidos
    def listar(self) -> list[Pedidos]:
        stmt = select(Pedidos)

        return list(self.session.scalars(stmt).all())

    #Listar pedido pelo ID
    def listar_id(self, id_pedido: int) -> Pedidos:
        stmt = select(Pedidos).where(Pedidos.id == id_pedido)

        return self.session.scalars(stmt).first()
