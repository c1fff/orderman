#buiseness logic
from src.auth.schemas import KellnerCreate, KellnerLogin, KellnerDelete
from src.auth.repository import create_kellner_db, check_kellner_db, delete_kellner_db
from sqlalchemy.ext.asyncio import AsyncSession


async def register_kellner(data: KellnerCreate, session: AsyncSession):
    existing = await check_kellner_db(session, data.pin)
    if existing:
        raise ValueError("Kellner with this PIN already exists")
    return await create_kellner_db(session, data.name, data.role, data.pin)

async def login_kellner(data: KellnerLogin, session: AsyncSession):
    return await check_kellner_db(session, data.pin)

async def delete_kellner(data: KellnerDelete, session: AsyncSession):
    existing = await check_kellner_db(session, data.pin)
    if not existing:
        raise ValueError("Kellner doesnt exist")
    return await delete_kellner_db(session, data.id, data.pin)









