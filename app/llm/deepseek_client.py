import os
import time
import logging
from dotenv import load_dotenv
from openai import OpenAI
from app.schema.response import GenerateResponse

load_dotenv()

MODEL = os.environ.get("DEEPSEEK_MODEL")
API_KEY = os.environ.get("DEEPSEEK_SILICONFLOW_API_KEY")
BASE_URL = os.environ.get("DEEPSEEK_BASE_URL")

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)


async def call_llm_deepseek(prompt: str, request_id: str):
    start_time = time.time()

    logging.info(f"MODEL={MODEL}")
    try:
        logging.info(f"[LLM][{request_id}] request prompt: {prompt[:100]}")

        messages = [
            {"role": "system", "content": "你是一个专业写作助手"},
            {"role": "user", "content": prompt}
        ]
        response = client.chat.completions.create( # type: ignore[call-overload]
            model=MODEL,# type: ignore[call-overload]
            messages=messages,# type: ignore[call-overload]
            temperature=0.7,
            stream=False,
        )

        content = response.choices[0].message.content
        reasoning = getattr(
            response.choices[0].message, "reasoning_content", None)
        tokens = response.usage.total_tokens

        cost = time.time() - start_time
        usage = getattr(response, "usage", None)
        logging.info(
            f"[LLM][{request_id}] reseponse cost={cost:.2f}s usage={usage} "
            f"content={content[:100]}"
        )

        return GenerateResponse(
            content=content,
            reasoning=reasoning,
            tokens=tokens
        )

    except Exception as e:
        cost = time.time() - start_time
        logging.info(
            f"[LLM][{request_id}] error cost={cost:.2f} "
            f"error={str(e)}",
            exc_info=True
        )
        raise
