from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class User(SQLModel, table=True):
    __tablename__ = "users" # type: ignore

    # id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    id: Optional[int] = Field(default=None, primary_key=True, index=True)
    username: str = Field(max_length=50, unique=True)
    password: str = Field(max_length=255)
    api_key: Optional[str] = Field(default=None, max_length=100, unique=True)
    balance: float = Field(default=10.0)
    status: int = Field(default=1)  # status enable=1, disable=0
    created_at: datetime = Field(default_factory=datetime.now)
    deleted_at: Optional[datetime] = Field(default=None)  # delete time
