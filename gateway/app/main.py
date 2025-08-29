from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    model: str
    messages: List[Message]

class Choice(BaseModel):
    index: int
    finish_reason: str
    message: Message

class ChatResponse(BaseModel):
    id: str
    object: str
    choices: List[Choice]
    usage: dict

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/v1/chat/completions", response_model=ChatResponse)
def chat(req: ChatRequest, authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="missing auth")
    # Placeholder: route to vLLM backend; here we stub a response
    reply = "Hello! (stub response from gateway)"
    return {
        "id": "cmpl_stub",
        "object": "chat.completion",
        "choices": [{
            "index": 0,
            "finish_reason": "stop",
            "message": {"role":"assistant","content": reply}
        }],
        "usage": {"prompt_tokens": 5, "completion_tokens": 5, "total_tokens": 10}
    }
