""" 회원가입, 로그인, 회원탈퇴, 토큰 등을 관리하는 라우터 영역.
    서드파티 로그인 OAuth 연결 및 관리도 포함한다. """



# prefix 와 붙어서 경로는 POST api/v1/auth/signup 이 된다.
from fastapi import APIRouter

from app.common.dependencies import DBSession
from app.core.redis_client import redis_client
from app.core.security import create_access_token
from app.modules.auth.auth_schemas import LoginRequest, TokenResponse, UserCreate, UserResponse
from app.modules.auth.auth_service import AuthService


router = APIRouter(prefix="/auth")

@router.post("/signup", response_model = UserResponse, status_code=201)
def signup(data:UserCreate, db: DBSession):
    """ 회원가입. """
    service = AuthService(db, redis_client)
    return service.create_me(data)

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest, db: DBSession) -> TokenResponse:
    """ 로그인. """
    service = AuthService(db, redis_client)
    user = service.authenticate_me(data)
    # app.core.security 에서 만들어둔 토큰 생성 메서드 호출 -> JWT 발급
    token = create_access_token(user.id)
    # TokenResponse 반환
    return TokenResponse(access_token=token)