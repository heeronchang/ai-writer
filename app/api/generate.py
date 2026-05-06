from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.user import User
from app.schema.request import GenerateRequest
from app.schema.response import Response, GenerateResponse
from app.service.writer_service import generate_article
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

    cost = calculate_cost(tokens)
    deduct_balance(user, cost, db)
    save_usage(user.id, tokens, cost, db)

    return Response[GenerateResponse].success(data=content)
