from typing import Optional, Tuple, List
from openai import AsyncOpenAI
from app.config import settings
from app.schemas import TriageResult
from app.prompts.triage_prompt import SYSTEM_PROMPT

client = AsyncOpenAI(api_key=settings.openai_api_key)


async def assess_symptoms(conversation_messages: List[dict]) -> Tuple[str, Optional[TriageResult]]:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *conversation_messages,
    ]

    response = await client.beta.chat.completions.parse(
        model=settings.openai_model,
        messages=messages,
        response_format=TriageResult,
        temperature=0.3,
        max_tokens=800,
    )

    reply_message = response.choices[0].message
    refusal = reply_message.refusal

    if refusal:
        return (
            "I'm unable to provide a medical assessment right now. Please consult a healthcare professional.",
            None,
        )

    triage_result = reply_message.parsed
    return triage_result.summary, triage_result
