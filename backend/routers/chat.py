from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List
from services.openai_service import stream_chat_response

router = APIRouter()

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]
    system_prompt: str = "You are a helpful AI assistant."

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    return StreamingResponse(
        stream_chat_response(
            messages=[m.dict() for m in request.messages],
            system_prompt=request.system_prompt
        ),
        media_type="text/event-stream"
    )
