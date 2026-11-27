""" 캐릭터 커스터마이징 모델. """

from sqlalchemy import CHAR, BigInteger, CheckConstraint, ForeignKey, Integer, SmallInteger, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from app.core.base import Base


class Custom(Base):
    """ 전체 커스텀 목록 """
    __tablename__ = "custom"
    __table_args__ = (
        UniqueConstraint("slot", "hex_color", name="uq_custom_slot_hex"),
        CheckConstraint(
            "slot IN ('hair', 'hair_color', 'face', 'eye', 'mouth', 'skin_tone', 'nation', 'origin')",
            name="ck_custom_slot",
        ),
        CheckConstraint("weight > 0", name="ck_custom_weight"),
        CheckConstraint(
            "color_palette IN ('base', 'random')",
            name="ck_custom_source",
        ),
        {"comment": "외형 후보와 생성이 확정된 HEX 색상"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="커스터마이즈 id",
    )
    slot: Mapped[str] = mapped_column(
        String(20),
        index=True,
        comment="커스터마이즈 부위: hair, hair_color, face, eye, mouth, skin_tone, nation, origin",
    )
    name: Mapped[str] = mapped_column(
        String(50),
        comment="커스터마이즈 이름",
    )
    grade: Mapped[int | None] = mapped_column(
        SmallInteger,
        comment="커스터마이즈 등급",
    )
    weight: Mapped[int | None] = mapped_column(
        Integer,
        comment="커스터마이즈 확률",
    )
    hex_color: Mapped[str | None] = mapped_column(
        CHAR(7),
        comment="커스터마이즈 hex 컬러",
    )
    color_palette: Mapped[str] = mapped_column(
        String(12),
        default="base",
        server_default="base",
        comment="커스터마이즈 팔레트: base=기본, random=무작위",
    )



class CharCustom(Base):
    """ 실제로 적용된 커스텀 코드. """
    __tablename__ = "char_custom"

    char_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("chars.id"), primary_key=True)
    hair: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    hair_color: Mapped[str | None] = mapped_column(CHAR(7), comment="머리색 HEX 코드")
    face: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    eye: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    mouth: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    skin_tone: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    nation: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))
    origin: Mapped[int | None] = mapped_column(BigInteger, ForeignKey("custom.id"))



class Reroll(Base):
    """ 커스터마이징 코드를 뽑을 수 있는 횟수 """
    __tablename__ = "reroll"
    __table_args__ = (
        CheckConstraint("count >= 0", name="ck_reroll_count"),
    )

    char_id: Mapped[int] = mapped_column(BigInteger, ForeignKey("chars.id"), primary_key=True)
    count: Mapped[int] = mapped_column(Integer)