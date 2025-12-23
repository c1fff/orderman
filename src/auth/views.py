from fastapi import APIRouter, HTTPException, Response, Depends
from src.auth.dependencies import security, config, require_admin, get_current_user, decode_token
from src.auth.services import register_kellner, login_kellner, delete_kellner
from src.auth.schemas import KellnerCreate, KellnerLogin, KellnerDelete
from src.db.session import SessionDep
from src.db.base import router as auth_router


router = APIRouter()


@router.get("/get_me")
async def get_me_endpoint(session: SessionDep, user = [Depends(get_current_user)]):
    return decode_token(user)

@router.post("/create", dependencies=[Depends(require_admin)])
async def create_kellner_endpoint(data: KellnerCreate, session: SessionDep):
    try:
        kellner = await register_kellner(data, session)
        return {"message": "Kellner is created", "kellner": kellner}
    except ValueError:
        raise HTTPException(status_code=400, detail=str(ValueError))

@router.post("/login")
async def login_kellner_endpoint(data: KellnerLogin, session: SessionDep, response: Response):
    kellner = await login_kellner(data, session)
    if not kellner:
        raise HTTPException(status_code=401, detail="Bad PIN or no such waiter")

    try:
        token = security.create_access_token(
            uid=str(kellner.id),
            data={"kellner_role": kellner.role}
        )
        response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)
        return token
    except ValueError:
        raise HTTPException(status_code=401, detail=str(ValueError))

#admina propissat
@router.post("/delete", dependencies=[Depends(require_admin)])
async def delete_kellner_endpoint(data: KellnerDelete, session: SessionDep):
    return await delete_kellner(data, session)







