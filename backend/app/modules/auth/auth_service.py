""" 회원가입 등 회원 관련 처리 로직. """

from fastapi import HTTPException
from redis import Redis
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import hash_pw, verify_pw
from app.modules.auth.auth_schemas import LoginRequest, UserCreate
from app.modules.users import usr_repository as usr_repo
from app.modules.users.usr_model import User

class AuthService:
    def __init__(self, db: Session, redis: Redis) -> None:
        self._db = db
        self._redis = redis
        # self._usr_repo = UsersRepository(db)
        # self._usr_svc = UserService(db)
    

    def create_me(self, data: UserCreate) -> User:
        """ 아이디 중복을 확인하고 새 회원을 생성한다. """
        # email로 DB 호출 결과.
        db = self._db
        existing_email = usr_repo.get_by_email(db, data.email)
        if existing_email is not None:
            raise HTTPException(
                status_code=409,    # Conflict
                detail="이미 사용 중인 이메일 입니다."
            )
        # data: 검증된 요청 데이터 / user: DB 에 저장할 모델 객체
        pw = data.password.get_secret_value()
        user = User(
            email=data.email,
            name=data.name,
            password=hash_pw(pw)
        )
        # 여기까지-- 회원 객체가 메모리에 생성된 상태.

        usr_repo.add_user(db, user)

        # 제약 추가: 동시에 같은 아이디로 가입할 때 발생하는 중복 오류 처리.
        try:
            db.commit()
            return user 
        except IntegrityError as exc:
            db.rollback()
            # exc.orig.args에서 MySQL 오류 코드와 메시지를 꺼낸다. 중복 오류코드: 1062
            error_code = exc.orig.args[0]
            error_message = exc.orig.args[1]
            # .endswith(): 메세지 끝에 적힌 키가 username의 고유 인덱스인지 확인
            if error_code == 1062 and error_message.endswith(
                ("for key 'name'", "for key 'users.name'")
            ):
                raise HTTPException(
                    status_code=409,
                    detail="이미 사용중인 아이디입니다."
                )
            # 인자 없는 raise: 방금 잡은 예외를 다시 올린다는 뜻.
            raise


    def authenticate_me(self, data: LoginRequest) -> User:
        """ 로그인 사용자 인증. """
        # 아이디로 사용자 조회
        user = usr_repo.get_by_email(self._db, data.email)
        # 비밀번호 검증
        data_pw = data.password.get_secret_value()
        if (
            user is None
            or user.password is None
            or not verify_pw(data_pw, user.password)
        ):
            raise HTTPException(
                status_code=401,    # Unauthorized
                detail="아이디 또는 비밀번호가 올바르지 않습니다.",
            )
        return user