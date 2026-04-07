from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatMessageBody(BaseModel):
    message: str


class ChatReplyBody(BaseModel):
    reply: str