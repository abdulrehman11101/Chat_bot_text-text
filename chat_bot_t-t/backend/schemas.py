from pydantic import BaseModel
from typing import List, Literal, Optional


Role = Literal["user", "assistant", "system"]


class ChatTurn(BaseModel):
    role: Role
    content: str


class ChatRequest(BaseModel):
    message: str
    history: Optional[List[ChatTurn]] = None


class ChatResponse(BaseModel):
    reply: str