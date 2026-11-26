""" 회원 데이터 조회 및 저장. """

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.users.usr_model import User


def get_by_id(db: Session, id: int) -> User | None:
    """ 식별자 id 로 회원을 조회한다. """
    stmt = (
        select(User)
        .where(User.id == id)
    )
    return db.scalar(stmt)


def get_by_email(db:Session, email:str) -> User | None:
    """ 로그인 이메일로 회원을 조회한다. """
    stmt = (
        select(User)
        .where(User.email == email)
    )
    return db.scalar(stmt)


def add_user(db: Session, user: User) -> User:
    """ 새 회원을 세션에 추가한다. """
    db.add(user)
    return user