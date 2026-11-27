from sqlalchemy import BigInteger, CheckConstraint, ForeignKey, ForeignKeyConstraint, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.base import Base


class Inventory(Base):
    """ 캐릭터의 인벤토리 """
    __tablename__ = "inventory"
    __table_args__ = (CheckConstraint("quantity > 0", name="ck_inventory_quantity"),)

    char_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("chars.id"),
        primary_key=True,
        comment="캐릭터 id",
    )
    item_code: Mapped[str] = mapped_column(
        String(64),
        primary_key=True,
        comment="아이템 코드(맵+종류+id+등급)",
    )
    item_name: Mapped[str] = mapped_column(
        String(64),
        comment="아이템 이름",
    )
    quantity: Mapped[int] = mapped_column(
        Integer,
        comment="아이템 수량",
    )


class CharEquip(Base):
    """ 캐릭터의 장비 """
    __tablename__ = "char_equip"
    __table_args__ = (
        ForeignKeyConstraint(
            ("char_id", "hat"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_hat_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "clothes"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_clothes_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "cape"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_cape_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "gloves"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_gloves_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "shoes"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_shoes_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "weapon"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_weapon_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "face"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_face_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "ring_1"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_ring_1_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "ring_2"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_ring_2_inventory",
        ),
        ForeignKeyConstraint(
            ("char_id", "necklace"),
            ("inventory.char_id", "inventory.item_code"),
            name="fk_char_equip_necklace_inventory",
        ),
    )

    char_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey("chars.id"), 
        primary_key=True
    )
    hat: Mapped[str | None] = mapped_column(
        String(64)
    )
    clothes: Mapped[str | None] = mapped_column(
        String(64)
    )
    cape: Mapped[str | None] = mapped_column(
        String(64)
    )
    gloves: Mapped[str | None] = mapped_column(
        String(64)
    )
    shoes: Mapped[str | None] = mapped_column(
        String(64)
    )
    weapon: Mapped[str | None] = mapped_column(
        String(64)
    )
    face: Mapped[str | None] = mapped_column(
        String(64)
    )
    ring_1: Mapped[str | None] = mapped_column(
        String(64)
    )
    ring_2: Mapped[str | None] = mapped_column(
        String(64)
    )
    necklace: Mapped[str | None] = mapped_column(
        String(64)
    )