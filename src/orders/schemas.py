from datetime import datetime
from pydantic import BaseModel
from typing import List, Optional


class OrderCreate(BaseModel):
    table_number: int
    kellner_id: int


class OrderItemCreate(BaseModel):
    menu_item_id: int
    quantity: int


class OrderItemResponse(BaseModel):
    id: int
    menu_item_id: int
    quantity: int
    price: float

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    table_number: int
    kellner_id: int
    status: str
    created_at: datetime
    total_amount: float
    items: List[OrderItemResponse] = []

    class Config:
        from_attributes = True
