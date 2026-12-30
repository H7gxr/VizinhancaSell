from sqlalchemy import select
from sqlalchemy.orm import Session

from src.backend.infra.models.usuariosModel import Usuario

def __init__(self, session: Session):
    self.session = session

def criar(self, usuario: Usuario) -> Usuario:
    self.session.add(usuario)
    self.session.flush
    self.session.refresh
    self.session.commit()

def listar(self) -> list[Usuario]:
    stmt = select(Usuario)

    return list(self.session.scalars(stmt).all())

def listar_id(self, id_usuario: int) -> Usuario:
    stmt = select(Usuario).where(Usuario.id == id_usuario)

    return self.session.scalars(stmt).first()
    

def deletar(self, id_usuario: int) -> None:
    self.session.delete(id_usuario)
    self.session.commit()
    