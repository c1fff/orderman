#db model ot menu

from sqlalchemy import String, Numeric, Text, Boolean, text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base

class Menu(Base):
    __tablename__ = "menu"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[str] = mapped_column(String(50))
    price: Mapped[float] = mapped_column(Numeric(10, 2))
    description: Mapped[str] = mapped_column(Text, nullable=True)
    available: Mapped[bool] = mapped_column(Boolean, default=True, server_default='true')

    # Relationship
    order_items: Mapped[list["OrderItem"]] = relationship(back_populates="menu_item")
