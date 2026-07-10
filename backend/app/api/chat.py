from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import SymptomInput, ChatResponse
from app.services.triage_service import assess_symptoms
from app.services.history_service import (
    get_or_create_session,
    save_message,
    get_conversation_history,
)

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat_endpoint(input: SymptomInput, db: AsyncSession = Depends(get_db)):
    session = await get_or_create_session(db, input.session_id)

    await save_message(db, session.id, "user", input.message)

    history = await get_conversation_history(db, session.id)

    reply, triage_result = await assess_symptoms(history)

    triage_data = triage_result.model_dump() if triage_result else None
    is_emergency = triage_result.triage_level == "emergency" if triage_result else False

    await save_message(db, session.id, "assistant", reply, triage_data)

    return ChatResponse(
        session_id=session.id,
        reply=reply,
        triage=triage_result,
        is_emergency=is_emergency,
    )
