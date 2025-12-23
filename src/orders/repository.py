from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.orders.models import Order, OrderItem

async def create_order_db(session: AsyncSession, table_number: int, kellner_id: int):
    new_order = Order(table_number=table_number, kellner_id=kellner_id)
    session.add(new_order)
    await session.commit()
    await session.refresh(new_order)
    return new_order

async def get_order_by_table_db(session: AsyncSession, table_number: int):
    res = await session.execute(
        select(Order)
        .where(Order.table_number == table_number, Order.status != 'closed')
    )
    return res.scalar_one_or_none()

async def get_active_orders_db(session: AsyncSession):
    res = await session.execute(select(Order).where(Order.status != 'closed'))
    return res.scalars().all()

async def add_item_to_order_db(session: AsyncSession, order_id: int, menu_item_id: int, quantity: int, price: float):
    new_item = OrderItem(
        order_id=order_id,
        menu_item_id=menu_item_id,
        quantity=quantity,
        price=price
    )
    session.add(new_item)
    await session.commit()
    await session.refresh(new_item)
    return new_item

async def delete_item_from_order_db(session: AsyncSession, item_id: int):
    res = await session.execute(select(OrderItem).where(OrderItem.id == item_id))
    item = res.scalar_one_or_none()
    if not item:
        return None
    order_id = item.order_id
    total_price = float(item.price) * item.quantity
    await session.delete(item)
    await session.commit()
    return {"order_id": order_id, "total_price": total_price}

async def update_order_status_db(session: AsyncSession, order_id: int, status: str):
    order = await session.get(Order, order_id)
    if not order:
        return None
    order.status = status
    await session.commit()
    await session.refresh(order)
    return order