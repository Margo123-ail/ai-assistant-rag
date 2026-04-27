from fastapi import APIRouter, HTTPException
from backend.db.sqlite_crud import get_all_sessions, get_messages

router = APIRouter()

@router.get("/sessions")
async def list_sessions():
    sessions = get_all_sessions()
    return sessions

@router.get("/sessions/{session_id}/messages")
async def session_messages(session_id: int):
    messages = get_messages(session_id)
    return messages
