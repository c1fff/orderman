"""Database setup: create tables and seed initial data."""

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.base import Base, engine
from src.auth.models import Kellner
from src.menu.models import Menu
from src.db.session import get_session

router = APIRouter(prefix="/db", tags=["Database"])

# Seed data: kellners (waiters)
SEED_KELLNERS = [
    {"name": "Admin", "role": "admin", "pin": "0000"},
    {"name": "Anna", "role": "kellner", "pin": "1234"},
    {"name": "Bruno", "role": "oberkellner", "pin": "5678"},
]

# Seed data: menu items by category
SEED_MENU = [
    # Salads
    {"name": "Caesar Salad", "category": "salads", "price": 8.50, "description": "Romaine, parmesan, croutons"},
    {"name": "Greek Salad", "category": "salads", "price": 7.50, "description": "Tomato, cucumber, feta, olives"},
    # Pizzas
    {"name": "Margherita", "category": "pizzas", "price": 12.00, "description": "Tomato, mozzarella, basil"},
    {"name": "Pepperoni", "category": "pizzas", "price": 14.00, "description": "Tomato, mozzarella, pepperoni"},
    {"name": "Hawaiian", "category": "pizzas", "price": 13.50, "description": "Ham, pineapple, mozzarella"},
    # Mains
    {"name": "Grilled Salmon", "category": "mains", "price": 18.00, "description": "With vegetables and rice"},
    {"name": "Beef Burger", "category": "mains", "price": 14.00, "description": "Angus beef, fries"},
    {"name": "Pasta Carbonara", "category": "mains", "price": 13.00, "description": "Bacon, egg, parmesan"},
    # Sides
    {"name": "French Fries", "category": "sides", "price": 4.00, "description": "Crispy golden fries"},
    {"name": "Garlic Bread", "category": "sides", "price": 5.00, "description": "Toasted with garlic butter"},
    # Desserts
    {"name": "Tiramisu", "category": "desserts", "price": 7.00, "description": "Classic Italian dessert"},
    {"name": "Chocolate Cake", "category": "desserts", "price": 6.50, "description": "Rich chocolate slice"},
    # Drinks
    {"name": "Cola", "category": "drinks", "price": 3.00, "description": "330ml"},
    {"name": "Water", "category": "drinks", "price": 2.50, "description": "Still or sparkling"},
    {"name": "Coffee", "category": "drinks", "price": 3.50, "description": "Espresso or americano"},
]


async def _ensure_tables():
    """Create all tables if they don't exist."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def _seed_kellners(session: AsyncSession) -> int:
    """Insert seed kellners if table is empty. Returns number added."""
    result = await session.execute(select(Kellner).limit(1))
    if result.scalar_one_or_none() is not None:
        return 0
    for row in SEED_KELLNERS:
        session.add(Kellner(**row))
    await session.commit()
    return len(SEED_KELLNERS)


async def _seed_menu(session: AsyncSession) -> int:
    """Insert seed menu items if table is empty. Returns number added."""
    result = await session.execute(select(Menu).limit(1))
    if result.scalar_one_or_none() is not None:
        return 0
    for row in SEED_MENU:
        session.add(Menu(**row))
    await session.commit()
    return len(SEED_MENU)


@router.post("/setup_db")
async def setup_db(session: AsyncSession = Depends(get_session)):
    """
    Create tables (if needed) and seed initial data:
    - Kellners (admin, waiters)
    - Menu items (salads, pizzas, mains, sides, desserts, drinks)
    Safe to call multiple times; only seeds when tables are empty.
    """
    await _ensure_tables()
    kellners_added = await _seed_kellners(session)
    menu_added = await _seed_menu(session)
    return {
        "message": "Database setup complete.",
        "tables_created": True,
        "kellners_seeded": kellners_added,
        "menu_items_seeded": menu_added,
    }
