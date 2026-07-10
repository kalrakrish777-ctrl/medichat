from typing import Optional, List, Dict
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models import Session, Message
import uuid
from datetime import datetime, timezone


async def create_session(db: AsyncSession) -> Session:
    session = Session(id=str(uuid.uuid4()))
    db.add(session)
    await db.commit()
    return session


async def get_or_create_session(db: AsyncSession, session_id: Optional[str]) -> Session:
    if session_id:
        result = await db.execute(select(Session).where(Session.id == session_id))
        session = result.scalar_one_or_none()
        if session:
            return session

    return await create_session(db)


async def save_message(
    db: AsyncSession,
    session_id: str,
    role: str,
    content: str,
    triage_data: Optional[Dict] = None,
) -> Message:
    message = Message(
        session_id=session_id,
        role=role,
        content=content,
        triage_data=triage_data,
    )
    db.add(message)

    result = await db.execute(select(Session).where(Session.id == session_id))
    session = result.scalar_one()
    session.updated_at = datetime.now(timezone.utc)

    await db.commit()
    await db.refresh(message)
    return message


async def get_conversation_history(
    db: AsyncSession, session_id: str, limit: int = 50
) -> List[Dict]:
    result = await db.execute(
        select(Message)
        .where(Message.session_id == session_id)
        .order_by(Message.created_at.desc())
        .limit(limit)
    )
    messages = list(reversed(result.scalars().all()))

    return [{"role": msg.role, "content": msg.content} for msg in messages]


async def get_session_messages(
    db: AsyncSession, session_id: str
) -> List[Message]:
    result = await db.execute(
        select(Message)
        .where(Message.session_id == session_id)
        .order_by(Message.created_at.asc())
    )
    return list(result.scalars().all())


async def list_sessions(db: AsyncSession) -> List[Dict]:
    result = await db.execute(
        select(
            Session.id,
            Session.created_at,
            Session.updated_at,
            func.count(Message.id).label("message_count"),
        )
        .outerjoin(Message)
        .group_by(Session.id)
        .order_by(Session.updated_at.desc())
    )

    return [
        {
            "id": row.id,
            "created_at": row.created_at,
            "updated_at": row.updated_at,
            "message_count": row.message_count,
        }
        for row in result.all()
    ]
