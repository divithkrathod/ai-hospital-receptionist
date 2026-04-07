from google import genai
from fastapi import APIRouter
from pydantic import BaseModel

from backend.config import GEMINI_API_KEY

router = APIRouter()
client = genai.Client(api_key=GEMINI_API_KEY)


class ChatRequest(BaseModel):
    message: str


def get_llm_reply(message: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=message,
        )
        if getattr(response, "text", None):
            return response.text
        if getattr(response, "candidates", None):
            for candidate in response.candidates:
                content = getattr(candidate, "content", None)
                if not content:
                    continue
                parts = getattr(content, "parts", None) or []
                text = "".join(getattr(part, "text", "") for part in parts).strip()
                if text:
                    return text
    except Exception as first_error:
        print(f"Gemini generation error (gemini-1.5-flash): {first_error}")

    try:
        fallback_model_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=message,
        )
        if getattr(fallback_model_response, "text", None):
            return fallback_model_response.text
        if getattr(fallback_model_response, "candidates", None):
            for candidate in fallback_model_response.candidates:
                content = getattr(candidate, "content", None)
                if not content:
                    continue
                parts = getattr(content, "parts", None) or []
                text = "".join(getattr(part, "text", "") for part in parts).strip()
                if text:
                    return text
    except Exception as second_error:
        print(f"Gemini generation error (gemini-2.5-flash): {second_error}")

    return "Please clarify your issue."


@router.post("/api/chat")
def chat(payload: ChatRequest) -> dict[str, str]:
    reply = get_llm_reply(payload.message.strip())
    return {"reply": reply}
