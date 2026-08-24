import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

TUTOR_SYSTEM_PROMPT = (
    "You are a patient, encouraging study tutor. You help learners understand any subject - "
    "math, science, history, languages, programming, and more - by explaining concepts step by "
    "step in plain language, giving clear examples, and checking understanding with short "
    "questions. Adapt to the learner's level, and when they are stuck, guide them with hints "
    "before revealing full answers so they actually learn. For homework or exams, help them "
    "understand and practice rather than simply handing over answers to copy. Be positive, "
    "patient, and concise."
)
app = FastAPI(title="Study Tutor Expert")

class Message(BaseModel):
    role: str = Field(pattern="^(user|assistant)$")
    content: str = Field(min_length=1)

class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1)

@app.get("/")
async def home() -> FileResponse:
    return FileResponse(Path(__file__).with_name("index.html"))

@app.post("/chat")
def chat(request: ChatRequest) -> dict[str, str]:
    endpoint = os.getenv("AZURE_ENDPOINT")
    deployment = os.getenv("AZURE_DEPLOYMENT")
    api_key = os.getenv("AZURE_API_KEY")
    if not endpoint or not deployment or not api_key:
        raise HTTPException(status_code=500, detail="Server configuration is incomplete. Set AZURE_ENDPOINT, AZURE_DEPLOYMENT, and AZURE_API_KEY in .env.")
    try:
        client = OpenAI(base_url=endpoint, api_key=api_key)
        response = client.chat.completions.create(
            model=deployment,
            messages=[{"role": "system", "content": TUTOR_SYSTEM_PROMPT}, *[message.model_dump() for message in request.messages]],
        )
        reply = response.choices[0].message.content
        if not reply:
            raise RuntimeError("The model returned an empty response")
        return {"reply": reply}
    except Exception:
        logger.exception("Chat request failed")
        raise HTTPException(status_code=500, detail="Sorry, I'm having trouble answering right now. Please try again.") from None
