"""아이템 정의와 맵별 획득처."""

from decimal import Decimal

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.core.base import Base


class Item(Base):
    __tablename__ = "items"
    __table_args__ = (
        CheckConstraint("sell_price >= 0", name="ck_items_sell_price"),
        CheckConstraint(
            "(is_edible = false AND recovery_type IS NULL AND recovery_amount IS NULL) "
            "OR (is_edible = true AND recovery_type IS NOT NULL "
            "AND recovery_type IN ('hp', 'mp', 'sp') "
            "AND recovery_amount IS NOT NULL AND recovery_amount > 0)",
            name="ck_items_recovery",
        ),
        CheckConstraint(
            "equip_slot IS NULL OR equip_slot IN "
            "('hat', 'clothes', 'cape', 'gloves', 'shoes', 'weapon', 'face', 'ring', 'necklace')",
            name="ck_items_equip_slot",
        ),
        {"comment": "게임 아이템 정의"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True
    )
    name: Mapped[str] = mapped_column(
        String(100),
        comment="아이템 이름"
    )
    grade: Mapped[str] = mapped_column(
        String(20),
        comment="아이템 고정 등급"
    )
    sell_price: Mapped[int] = mapped_column(
        BigInteger,
        default=0,
        server_default="0",
        comment="아이템 한 개의 판매 가격"
    )
    is_edible: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="0",
        comment="먹을 수 있는 아이템 여부",
    )
    recovery_type: Mapped[str | None] = mapped_column(
        String(8),
        comment="회복 종류")
    recovery_amount: Mapped[int | None] = mapped_column(
        Integer,
        comment="회복량"
    )
    equip_slot: Mapped[str | None] = mapped_column(
        String(12),
        comment="장착 가능한 부위"
    )
    description: Mapped[str | None] = mapped_column(
        Text,
        comment="아이템 설명"
    )


class ItemSource(Base):
    __tablename__ = "item_sources"
    __table_args__ = (
        CheckConstraint(
            "method IN ('drop', 'natural', 'craft')",
            name="ck_item_sources_method",
        ),
        CheckConstraint(
            "(method = 'craft' AND map_name IS NULL) OR "
            "(method IN ('drop', 'natural') AND map_name IS NOT NULL)",
            name="ck_item_sources_method_map",
        ),
        CheckConstraint(
            "drop_rate IS NULL OR (drop_rate >= 0 AND drop_rate <= 1)",
            name="ck_item_sources_drop_rate",
        ),
        Index("ix_item_sources_map_item", "map_name", "item_id"),
        {"comment": "아이템을 얻을 수 있는 맵, 방법과 확률"},
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        primary_key=True,
        autoincrement=True,
        comment="획득처 id",
    )
    item_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("items.id"),
        index=True,
        comment="아이템 id",
    )
    method: Mapped[str] = mapped_column(
        String(12),
        comment="획득 방법: drop, natural, craft"
    )
    map_name: Mapped[str | None] = mapped_column(
        BigInteger,
        comment="획득 맵 name, craft 일 경우 NULL"
    )
    source_name: Mapped[str | None] = mapped_column(
        String(100),
        comment="몬스터, 탐사 지점 또는 제작법 이름"
    )
    # Decimal: 소수점 자리까지 정확하게 쓰기 위한 타입. 0~1 사이의 숫자로 작성한다. 백분율 구할시엔 해당 값 x 100
    # Numeric(m,n): 소수점이 있는 숫자를 정확하게 쓰기 위한 DB 타입. 첫 인자는 총 자리 수, 둘째 인자는 소수점 아래 수를 뜻함.
    drop_rate: Mapped[Decimal | None] = mapped_column(
        Numeric(3, 2),
        comment="획득 확률: 0~1, 확률을 직접 적용하지 않으면 NULL"
    )
