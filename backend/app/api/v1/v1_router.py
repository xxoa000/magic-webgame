""" v1 로 버전 관리. 이후 업데이트시 v2, v3... 등등 """

from fastapi import APIRouter

from app.modules.auth.auth_router import router as auth_router
from app.modules.users.usr_router import router as usr_router

v1_router = APIRouter(prefix="/v1")
v1_router.include_router(usr_router)
v1_router.include_router(auth_router)