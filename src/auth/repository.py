from src.auth.models import Kellner
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

async def create_kellner_db(session: AsyncSession, name: str, role: str, pin: str):
    new_kellner = Kellner(name=name, role=role, pin=pin)
    session.add(new_kellner)
    await session.commit()
    await session.refresh(new_kellner)
    return new_kellner

async def check_kellner_db(session: AsyncSession, pin: str):
    res = await session.execute(select(Kellner).where(Kellner.pin == pin))
    kellner = res.scalar_one_or_none()
    return kellner

async def delete_kellner_db(session:AsyncSession, id: str, pin: str):
    res = await session.execute(delete(Kellner).where(Kellner.id == id, Kellner.pin == pin))
    await session.commit()
    return res

