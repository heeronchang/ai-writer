from pydantic import BaseModel, Field
from typing import Optional, Generic, TypeVar, Any

T = TypeVar("T")


class Response(BaseModel, Generic[T]):
    code: int = Field(default=0, description="status code")
    message: str = Field(default="success", description="message")
    data: Optional[T] = Field(default=None, description="data")

    class Config:
        json_schema_extra = {
            "example": {
                "code": 0,
                "message": "success",
                "data": None
            }
        }

    @classmethod
    def success(
        cls, data: T = None,
        message: str = "success"
    ) -> "Response[T]":
        """response success"""
        return cls(code=0, message=message, data=data)

    @classmethod
    def error(cls, message: str, code: int = 0) -> "Response":
        """reponse error"""
        return cls(code=code, message=message, data=None)


class GenerateResponse(BaseModel):
    content: str
    reasoning: Optional[str] = None
    tokens: Optional[int] = 0
    done: Optional[bool] = True
