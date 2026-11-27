""" 여러 기능에서 사용되는 공통 의존성 코드는 여기에 적는다. """

from typing import Annotated

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import InvalidTokenError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.modules.users import usr_repository as usr_repo
from app.modules.users.usr_model import User


DBSession = Annotated[Session, Depends(get_db)]

""" JWT 토큰 관련 공용 코드. """
# 내부 메서드. Authorization 헤더에서 Bearer 토큰을 읽는 의존성
_bearer_scheme = HTTPBearer(
    auto_error=False,
    description="Access Token (Bearer)"
)
# Token 헤더에서 값을 꺼내온다. 헤더가 없을 경우 None
BearerCredentials = Annotated[
    HTTPAuthorizationCredentials | None,
    Depends(_bearer_scheme),
]


# 토큰으로부터 로그인 사용자의 id 를 꺼낸다.
def get_current_user(
        db: DBSession,
        credentials: BearerCredentials
) -> User:
    """ Access Token 을 검증하고 현재 유저를 반환한다. """

    if credentials is None:
        raise HTTPException(
            status_code=401,    # Unauthorized
            detail="AccessToken이 필요합니다."
        )

    # 인증 헤더에서 'bearer'를 제외한 토큰 문자열을 꺼낸다.
    token = credentials.credentials
    try:
        # 토큰의 서명과 만료 시각을 확인하고, sub 에서 회원 ID 를 꺼낸다.
        user_id = decode_access_token(token)
    except (InvalidTokenError, ValueError) as exc:
        # 토큰이 유효하지 않거나, id 를 정수로 바꿀수 없으면 401 반환
        # from exc: 디버깅할 때 토큰 검증이 실패한 이유를 확인할 수 있도록 원래 예외를 남긴다.
        raise HTTPException(
            status_code=401,    # Unauthorized
            detail="AccessToken이 필요합니다.",
        ) from exc

    # DB users TABLE 에서 id 로 해당 사용차를 조회한다.
    user = usr_repo.get_by_id(db, user_id)
    if user is None:
        raise HTTPException(
            status_code=401,    # Unauthorized
            detail="인증이 필요합니다.",
        )
    return user

CurrentUser = Annotated[User, Depends(get_current_user)]