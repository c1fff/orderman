from typing import Optional
from pydantic import BaseModel


class MenuItem(BaseModel):
    id: int
    name: str
    category: str
    price: float
    description: Optional[str]
    available: bool

    class Config:
        from_attributes = True