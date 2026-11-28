""" 비밀번호 해시 및 JWT 인증 관련 보안(예정) 기능. """

import jwt
from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash
from app.core.config import settings

# pw_hasher: 비밀번호를 해시하고 검증할 객체
# 호출시 라이브러리 내부에서 권장 해시 알고리즘인 Argon2 해시를 쓰도록 설정된다.
pw_hasher = PasswordHash.recommended()


def hash_pw(password:str) -> str:
    """ 비밀번호 암호화. """
    # 해시 결과 변환
    return pw_hasher.hash(password)


def verify_pw(password:str, hashed_pw:str) -> bool:
    """ 비밀번호 검증. """
    return pw_hasher.verify(password, hashed_pw)


def create_access_token(user_id: int) -> str:
    """ AccessToken 생성. """
    now = datetime.now(timezone.utc)
    # 사용자 ID 와 만료 시각으로 payload 딕셔너리 만들기
    # sub: subject-토큰의 주인, exp: expiration-만료시간
    # timedelta(): 시간의 길이를 나타내는 객체
    payload = {
        "sub": str(user_id),
        "exp": now + timedelta(minutes=15),
    }
    # payload에 서명하고 JWT토큰 문자열 변환
    return jwt.encode(
        payload,
        settings.JWT_SECRET_KEY,
        algorithm="HS256",
    )


def decode_access_token(token: str) -> int:
    """ access token 을 검증하고 회원 id 를 반환한다. """
    payload = jwt.decode(
        token,
        settings.JWT_SECRET_KEY,
        algorithms=["HS256"],
        options={"require": ["sub", "exp"]},
    )
    return int(payload["sub"])