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

        db = self._db
        existing_email = usr_repo.get_by_email(db, data.email)      # email로 DB 호출 결과.
        if existing_email is not None:
            raise HTTPException(status_code=409, detail="이미 사용 중인 이메일 입니다.")    # Conflict

        pw = data.password.get_secret_value()   # data: 검증된 요청 데이터
        user = User(                            # user: DB 에 저장할 모델 객체
            email=data.email,
            name=data.name,
            password=hash_pw(pw)
        )
        # 여기까지-- 회원 객체가 메모리에 생성된 상태.
        usr_repo.add_user(db, user)

        try:                                 # 제약 추가: 동시에 같은 아이디로 가입할 때 발생하는 중복 오류 처리.
            db.commit()
            return user 
        except IntegrityError as exc:
            db.rollback()
            error_code = exc.orig.args[0]   # exc.orig.args에서 MySQL 오류 코드와 메시지를 꺼낸다. 중복 오류코드: 1062
            error_message = exc.orig.args[1]
            # .endswith(): 메세지 끝에 적힌 키가 username의 고유 인덱스인지 확인
            if error_code == 1062 and error_message.endswith(("for key 'name'", "for key 'users.name'")):
                raise HTTPException(status_code=409, detail="이미 사용중인 아이디입니다.")      # Conflict
            raise                           # 인자 없는 raise: 방금 잡은 예외를 다시 올린다는 뜻.


    def authenticate_me(self, data: LoginRequest) -> User:
        """ 로그인 요청받은 사용자의 인증 처리. """
        user = usr_repo.get_by_email(self._db, data.email)  # 아이디로 사용자 조회
        if user is None:
            raise HTTPException(status_code=401, detail="아이디 또는 비밀번호가 올바르지 않습니다.")
        data_pw = data.password.get_secret_value()          # 비밀번호 검증
        if user.password is None or not verify_pw(data_pw, user.password):
            raise HTTPException(status_code=401, detail="아이디 또는 비밀번호가 올바르지 않습니다.")    # Unauthorized
        return user