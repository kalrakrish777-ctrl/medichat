from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.schemas import MessageResponse, SessionResponse
from app.services.history_service import get_session_messages, list_sessions

router = APIRouter(prefix="/api", tags=["history"])


@router.get("/sessions", response_model=List[SessionResponse])
async def get_sessions(db: AsyncSession = Depends(get_db)):
    return await list_sessions(db)


@router.get("/history/{session_id}", response_model=List[MessageResponse])
async def get_history(session_id: str, db: AsyncSession = Depends(get_db)):
    messages = await get_session_messages(db, session_id)
    return [
        MessageResponse(
            id=msg.id,
            role=msg.role,
            content=msg.content,
            triage_data=msg.triage_data,
            created_at=msg.created_at,
        )
        for msg in messages
    ]
