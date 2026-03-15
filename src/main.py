import uvicorn
from fastapi import FastAPI
from src.auth.views import router as auth_router
from src.menu.views import router as menu_router
from src.orders.views import router as orders_router
from src.db.base import engine, Base
from src.auth.models import Kellner
from src.menu.models import Menu
from src.orders.models import Order, OrderItem
from src.db.setup import router as db_setup_router

app = FastAPI()

app.include_router(auth_router, prefix="/auth")
app.include_router(menu_router, prefix="/menu")
app.include_router(orders_router, prefix="/orders")
app.include_router(db_setup_router)

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)






