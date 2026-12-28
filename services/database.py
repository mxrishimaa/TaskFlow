from sqlalchemy import create_engine
from services.models import Base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///taskflow.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}

)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

def criar_tabelas():
    Base.metadata.create_all(bind=engine)

