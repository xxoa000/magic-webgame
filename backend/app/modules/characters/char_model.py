""" 캐릭터 DB 설정. """


from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, Integer, SmallInteger, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.base import Base


class Char(Base):
    __tablename__="chars"
    __table_args__=(
        {"comment":"캐릭터 목록"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="캐릭터 고유 id",
    )

    user_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
        comment="계정 고유 id"
    )

    profile: Mapped[str | None] = mapped_column(
        String(255),
        # TODO: 기본 프로필 이미지 생성 후 default 설정. nullable=False
        nullable=True,
        # default="",
        # server_default="",
        comment="캐릭터 프로필 이미지의 저장 키",
    )

    name: Mapped[str | None] = mapped_column(
        String(50),
        unique=True,
        nullable=True,
        comment="캐릭터 이름",
    )

    gender: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        comment="캐릭터 성별: 0=여성, 1=남성"
    )

    age: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        comment="캐릭터 나이: 1=아이, 2=소년, 3=청년, 4=성인, 5=중년, 6=노년",
    )

    hp: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=10,
        server_default="10",
        comment="캐릭터 HP",
    )

    mp: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=10,
        server_default="10",
        comment="캐릭터 MP",
    )

    sp: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=100,
        server_default="100",
        comment="캐릭터 스테미나",
    )

    lv: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=1,
        server_default="1",
        comment="캐릭터 레벨",
    )

    exp: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=0,
        server_default="0",
        comment="캐릭터 경험치",
    )

    role: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        default=1,
        server_default="1",
        comment="캐릭터 위계: 0=금지 마법사, 1=선택받은 아이, 2=마법 학도, 3=견습 마법사, 4=정식 마법사, 5=수석 마법사, 6=마도사, 7=마탑주, 8=현자, 9=고유 이명"
    )

    status: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        default=1,
        server_default="1",
        comment="캐릭터 상태: 0=사망, 1=생존"
    )

    gold: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        default=0,
        server_default="0",
        comment="캐릭터 소지금",
    )



class CharStory(Base):
    __tablename__ = "char_story"
    __table_args__ = (
        CheckConstraint("season_no >= 1", name="ck_char_story_season_no"),
        {"comment": "캐릭터의 시즌별 서사 요약"}
    )

    char_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("chars.id"),
        primary_key=True,
        comment="캐릭터 id",
    )

    season_no: Mapped[int] = mapped_column(
        Integer,
        nullable=True,
        comment="시즌 no",
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
        comment="사용자가 작성한시즌별 서사",
    )

