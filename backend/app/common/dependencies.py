""" 여러 기능에서 사용되는 공통 의존성 코드는 여기에 적는다. """

from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db


DBSession = Annotated[Session, Depends(get_db)]