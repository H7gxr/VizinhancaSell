from sqlalchemy import create_engine
from sqlalchemy import sessionmaker, DeclarativeBase

#URL de conexâo
DATABASE_URL = "sqllite:///./vizinhancasell.db"

#Engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

#SessionLocal
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

#Classe Base dos Modelos
class Base(DeclarativeBase):
    pass

#Dependencia para o FastAPI
def get_db():
    db = sessionmaker()
    try:
        yield db
    finally:
        db.close()
