from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.auth.jwt_handler import decode_jwt
from openai import OpenAI
import os, uuid
from app.utils.conversation import conversations

router = APIRouter()

# ✅ Configure auth and explicitly check credentials
auth_scheme = HTTPBearer(auto_error=False)

openai = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def auth_user(credentials: HTTPAuthorizationCredentials = Depends(auth_scheme)):
    if not credentials or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=403, detail="Not authenticated")

    payload = decode_jwt(credentials.credentials)
    if not payload:
        raise HTTPException(status_code=403, detail="Invalid or expired token")

    return payload["user_id"]

# ✅ GET /api/new_conversation
@router.get("/new_conversation")
def new_conversation(user_id: str = Depends(auth_user)):
    conv_id = str(uuid.uuid4())
    conversations[conv_id] = []
    return {"conversation_id": conv_id}

# ✅ POST /api/chat
@router.post("/chat")
def chat_with_ai(message: dict, user_id: str = Depends(auth_user)):
    conv_id = message.get("conversation_id")
    msg = message.get("message")
    if conv_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    history = conversations[conv_id]
    history.append({"role": "user", "content": msg})
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=history
    )
    ai_reply = response.choices[0].message.content
    history.append({"role": "assistant", "content": ai_reply})
    return {"response": ai_reply}
