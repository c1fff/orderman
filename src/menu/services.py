from src.menu.schemas import MenuItem
from src.menu.repository import get_menu_db, get_menu_category_db
from sqlalchemy.ext.asyncio import AsyncSession

async def get_menu_service(session: AsyncSession):
    return await get_menu_db(session)

async def get_menu_category_service(category: str, session: AsyncSession):
    return await get_menu_category_db(session, category)