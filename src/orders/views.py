from fastapi import APIRouter, Depends
from typing import List
from src.db.session import SessionDep
from src.orders.services import (
    create_order_service,
    get_order_by_table_service,
    get_active_orders_service,
    add_item_to_order_service,
    delete_item_from_order_service,
    update_order_status_service
)
from src.orders.schemas import OrderCreate, OrderItemCreate, OrderResponse, OrderItemResponse
from src.auth.dependencies import require_oberkellner, get_current_user

router = APIRouter(tags=["Orders"])

@router.post("/create_order", response_model=OrderResponse, dependencies=[Depends(get_current_user)])
async def create_order(data: OrderCreate, session: SessionDep):
    return await create_order_service(session, data)

@router.get("/order/table/{table_number}", response_model=OrderResponse)
async def get_order_by_table(table_number: int, session: SessionDep):
    return await get_order_by_table_service(session, table_number)

@router.get("/orders/active", response_model=List[OrderResponse])
async def get_active_orders(session: SessionDep):
    return await get_active_orders_service(session)

@router.post("/orders/{order_id}/items", response_model=OrderItemResponse, dependencies=[Depends(get_current_user)])
async def add_item_to_order(order_id: int, data: OrderItemCreate, session: SessionDep):
    return await add_item_to_order_service(session, order_id, data)

@router.delete("/orders/items/{item_id}", dependencies=[Depends(require_oberkellner)])
async def delete_item_from_order(item_id: int, session: SessionDep):
    return await delete_item_from_order_service(session, item_id)

@router.patch("/orders/{order_id}/status", response_model=OrderResponse)
async def update_order_status(order_id: int, status: str, session: SessionDep):
    return await update_order_status_service(session, order_id, status)