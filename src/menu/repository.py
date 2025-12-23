from src.menu.models import Menu
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from src.menu.schemas import MenuItem


async def get_menu_db(session: AsyncSession):
    res = await session.execute(select(Menu))
    return res.scalars().all()

async def get_menu_category_db(session: AsyncSession, category: str):
    category = category.strip().lower()
    res = await session.execute(select(Menu).where(Menu.category == category))
    menu = res.scalars().all()
    return menu