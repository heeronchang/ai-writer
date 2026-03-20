from fastapi import APIRouter
from app.schema.request import GenerateRequest
from app.service.writer_service import generate_article
from app.utils.request_trace_id import generate_request_id

router = APIRouter()


@router.post("/generate")
async def generate(req: GenerateRequest):
    request_id = generate_request_id()
    content = await generate_article(req, request_id)
    return {
        "code": 0,
        "message": "success",
        "data": {
            "title": req.title,
            **content
        }
    }
