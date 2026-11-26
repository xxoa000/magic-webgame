""" 회원 요청 및 응답 데이터 스키마. """

import re

from pydantic import BaseModel, ConfigDict, EmailStr, Field, SecretStr, field_validator

# BaseModel: 요청, 응답 데이터 구조오 검증 규칙 정의
class UserCreate(BaseModel):
    """ 회원가입 요청 데이터와 입력값 검증 규칙. """
    email: EmailStr
    name: str = Field(
        min_length=4,
        max_length=50,
        pattern=r"^[가-힣A-Za-z0-9_]+$",
    )
    password: SecretStr = Field(
        min_length=8,
        max_length=128
    )

    # @field_validator() 를 붙이면 해당 클래스를 만들때 자동으로 호출된다.
    @field_validator("password")
    @classmethod
    def validate_password(cls, value: SecretStr) -> SecretStr:
        if not re.fullmatch(r"[a-z0-9_]+", value.get_secret_value()):
            raise ValueError("비밀번호는 영문 소문자, 숫자, _만 사용할 수 있습니다.")
        return value

class UserResponse(BaseModel):
    """ 회원가입 응답 데이터. """
    id: int
    email: EmailStr
    name: str
    # ConfigDict(): Pydantic 모델의 동작 방식을 정하는 설정용 딕셔너리.
    # from_attributes=True: 
    #   Pydantic 이 SQLAlchemy 의 User 객체에서 user.id, user.username 같은 속성에서 값을 읽게 하는 설정.
    model_config = ConfigDict(from_attributes=True)


class LoginRequest(BaseModel):
    """ 로그인 요청. """
    email: EmailStr
    password: SecretStr


class TokenResponse(BaseModel):
    """ 토큰 응답. """
    access_token: str
    token_type: str = "bearer"


