""" health 체크.
    FastAPI 가 요청에 응답할 수 있는지 확인한다. """

from fastapi import APIRouter

import app

router = APIRouter(prefix="/health", tags=["health"])
# TODO: logger = get_logger(__name__)

@router.get("/health")
def health():
    """ 서버가 요청을 받고 응답할 수 있는지 확인하는 기능. """

    return {"status":"ok"}