from fastapi import APIRouter, HTTPException, Response, Depends
from src.menu.services import get_menu_service, get_menu_category_service
from src.menu.schemas import  MenuItem
from src.db.session import SessionDep
from src.auth.dependencies import security, config, require_admin, get_current_user
router = APIRouter(tags=["Menu"])


@router.get("/get_menu")
async def get_menu(session: SessionDep):
    return await get_menu_service(session)

@router.get("/get_menu/category")
async def get_menu_category(category: str, session: SessionDep):
    return await get_menu_category_service(category, session)


