"""update users table

Revision ID: 34723d04d4b0
Revises: 1e3e1db618f2
Create Date: 2026-11-26 09:35:44.542820

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '34723d04d4b0'
down_revision: Union[str, Sequence[str], None] = '1e3e1db618f2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column(
        "users",
        "username",
        new_column_name="name",
        existing_type=mysql.VARCHAR(length=50),
        existing_comment="로그인 아이디",
        comment="이름 or 닉네임",
        nullable=True,
    )
    op.add_column(
        "users",
        sa.Column(
            "email",
            sa.String(length=255),
            nullable=True,
            comment="이메일 = 로그인 아이디",
        ),
    )
    op.create_unique_constraint("uq_users_email", "users", ["email"])

    op.alter_column(
        "users",
        "password_hash",
        existing_type=mysql.VARCHAR(length=255),
        existing_comment="비밀번호 해시",
        nullable=True,
    )
    op.alter_column(
        "users",
        "status",
        existing_type=mysql.SMALLINT(),
        existing_nullable=False,
        existing_server_default=sa.text("'1'"),
        existing_comment="계정 상태: 0=휴면, 1=활성, 3=제재, 9=탈퇴",
        comment="계정 상태: 0=휴면, 1=활성, 2=탈퇴유예, 3=제재중, 9=탈퇴",
    )
    op.execute(
        "ALTER TABLE users DROP CHECK ck_users_status, "
        "ADD CONSTRAINT ck_users_status CHECK (status IN (0, 1, 2, 3, 9))"
    )


def downgrade() -> None:
    # 기존 스키마로 돌아갈 수 있는지 DDL을 실행하기 전에 확인한다.
    incompatible_row = op.get_bind().execute(
        sa.text(
            "SELECT 1 FROM users "
            "WHERE name IS NULL OR password_hash IS NULL OR status = 2 "
            "LIMIT 1"
        )
    ).first()
    if incompatible_row is not None:
        raise RuntimeError(
            "name 또는 password_hash가 NULL이거나 status가 2인 회원이 있어 "
            "이전 스키마로 돌아갈 수 없습니다."
        )

    op.execute(
        "ALTER TABLE users DROP CHECK ck_users_status, "
        "ADD CONSTRAINT ck_users_status CHECK (status IN (0, 1, 3, 9))"
    )
    op.alter_column(
        "users",
        "status",
        existing_type=mysql.SMALLINT(),
        existing_nullable=False,
        existing_server_default=sa.text("'1'"),
        existing_comment="계정 상태: 0=휴면, 1=활성, 2=탈퇴유예, 3=제재중, 9=탈퇴",
        comment="계정 상태: 0=휴면, 1=활성, 3=제재, 9=탈퇴",
    )
    op.alter_column(
        "users",
        "password_hash",
        existing_type=mysql.VARCHAR(length=255),
        existing_comment="비밀번호 해시",
        nullable=False,
    )
    op.alter_column(
        "users",
        "name",
        new_column_name="username",
        existing_type=mysql.VARCHAR(length=50),
        existing_comment="이름 or 닉네임",
        comment="로그인 아이디",
        nullable=False,
    )
    op.drop_constraint("uq_users_email", "users", type_="unique")
    op.drop_column("users", "email")