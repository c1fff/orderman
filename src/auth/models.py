# db model ot Kellner
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base

class Kellner(Base):
    __tablename__ = "kellners"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String)
    role: Mapped[str] = mapped_column(String)
    pin: Mapped[str] = mapped_column(String(4))

    # Relationship
    orders: Mapped[list["Order"]] = relationship(back_populates="kellner")
