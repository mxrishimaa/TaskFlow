from sqlalchemy import String, Integer, Boolean
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Tarefa(Base):
    __tablename__ = "tarefas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tarefa: Mapped[int] = mapped_column(String(150), nullable=False)
    descricao: Mapped[int] = mapped_column(String(150), nullable=False)
    concluida: Mapped[int] = mapped_column(Boolean, default=False)
    andamento: Mapped[int] = mapped_column(String, default="Em andamento")