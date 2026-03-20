from pydantic import BaseModel


class GenerateRequest(BaseModel):
    title: str
    length: int = 500
    style: str = "通用"
    language: str = "zh"
