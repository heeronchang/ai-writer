from fastapi import APIRouter, Depends, Header, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.schema.request import GenerateRequest
from app.schema.response import Response, GenerateResponse
from app.service.writer_service import (
    generate_article, generate_article_stream
)
from app.service.billing_service import (
    calculate_cost, deduct_balance, save_usage
)
from app.utils.request_trace_id import generate_request_id
from app.utils.redis_client import rate_limit
from app.core.security import decode_token

router = APIRouter()


def get_user(authorization: str = Header(...), db: Session = Depends(get_db)):
    token = authorization.replace("Bearer ", "")
    payload = decode_token(token)
    return db.query(User).get(payload["user_id"])


@router.post("/generate")
async def generate(req: GenerateRequest,
                   user=Depends(get_user),
                   db: Session = Depends(get_db)):
    # limit request rate
    if not await rate_limit(user.id):
        raise HTTPException(429, "Too Many Requests")

    request_id = generate_request_id()
    content = await generate_article(req, request_id)
    tokens = content.tokens

    cost = calculate_cost(tokens or 0)
    deduct_balance(user, cost, db)
    save_usage(user.id, tokens, cost, db)

    return Response[GenerateResponse].success(data=content)


@router.post("/generate/bystream")
async def generate_bystream(
    req: GenerateRequest,
    user=Depends(get_user),
    db: Session = Depends(get_db)
):
    # limit request
    if not rate_limit(user.id):
        raise HTTPException(429, "Too Many Requests")

    # TODO tokens cost

    request_id = generate_request_id()
    return StreamingResponse(
        await generate_article_stream(req, request_id),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no"  # 禁用 nginx 缓冲
        }
    )
