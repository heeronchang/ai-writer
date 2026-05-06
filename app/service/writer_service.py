from app.llm.deepseek_client import call_llm_deepseek, call_llm_deepseek_stream
from app.schema.request import GenerateRequest


def build_prompt(req: GenerateRequest):
    return f"""
请根据以下标题生成一篇文章：

标题：{req.title}

要求：
- 字数：约{req.length}字
- 风格：{req.style}
- 语言：{req.language}
- 结构清晰，有逻辑，有小标题
"""


async def generate_article(req: GenerateRequest, request_id: str):
    prompt = build_prompt(req)
    # TODO 多模型切换
    result = await call_llm_deepseek(prompt, request_id)
    return result


async def generate_article_stream(req: GenerateRequest, request_id: str):
    prompt = build_prompt(req)
    result = await call_llm_deepseek_stream(prompt, request_id)
    return result
