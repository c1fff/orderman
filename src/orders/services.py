from fastapi import HTTPException, status
from src.menu.models import Menu
from src.orders.models import Order
from src.orders.repository import (
    create_order_db,
    get_order_by_table_db,
    get_active_orders_db,
    add_item_to_order_db,
    delete_item_from_order_db,
    update_order_status_db
)
from src.orders.schemas import OrderCreate, OrderItemCreate
from sqlalchemy.ext.asyncio import AsyncSession


async def create_order_service(session: AsyncSession, data: OrderCreate):
    if data.table_number < 1 or data.table_number > 40:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Table number must be between 1 and 40"
        )

    existing = await get_order_by_table_db(session, data.table_number)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="There is already an active order on this table"
        )

    return await create_order_db(session, data.table_number, data.kellner_id)


async def get_order_by_table_service(session: AsyncSession, table_number: int):
    order = await get_order_by_table_db(session, table_number)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No order found on this table"
        )
    return order


async def get_active_orders_service(session: AsyncSession):
    orders = await get_active_orders_db(session)
    if not orders:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No active orders"
        )
    return orders


async def add_item_to_order_service(session: AsyncSession, order_id: int, data: OrderItemCreate):
    order = await session.get(Order, order_id)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    if order.status == 'closed':
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot add items to closed order"
        )

    menu_item = await session.get(Menu, data.menu_item_id)
    if not menu_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Menu item not found"
        )

    if not menu_item.available:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Menu item is not available"
        )

    price = float(menu_item.price)
    item = await add_item_to_order_db(session, order_id, data.menu_item_id, data.quantity, price)

    order.total_amount = float(order.total_amount) + (price * data.quantity)
    await session.commit()

    return item


async def delete_item_from_order_service(session: AsyncSession, item_id: int):
    result = await delete_item_from_order_db(session, item_id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )

    order = await session.get(Order, result["order_id"])
    if order:
        order.total_amount = float(order.total_amount) - result["total_price"]
        if order.total_amount < 0:
            order.total_amount = 0
        await session.commit()

    return {"message": "Item deleted successfully"}


async def update_order_status_service(session: AsyncSession, order_id: int, new_status: str):
    valid_statuses = ['new', 'in_progress', 'ready', 'closed']
    if new_status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid status. Must be one of: {', '.join(valid_statuses)}"
        )

    order = await update_order_status_db(session, order_id, new_status)
    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order