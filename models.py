from database import Base
from sqlalchemy.orm import Mapped, mapped_column

class Todos(Base):
    __tablename__ = "todos"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(index=True)
    description: Mapped[str] = mapped_column(index=True)
    priority: Mapped[int] = mapped_column(index=True)
    completed: Mapped[bool] = mapped_column(default=False)
    