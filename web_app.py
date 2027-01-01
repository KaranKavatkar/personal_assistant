import threading
from pathlib import Path

from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel

from assistant import Assistant
from skills.reminders import Reminders

app = FastAPI()
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])

outbox = []                  # reminders waiting to be shown in the browser
bot = Assistant()
bot.reminders = Reminders(outbox.append)
lock = threading.Lock()      # handle one message at a time
PAGE = Path(__file__).parent / "web" / "index.html"


class Message(BaseModel):
    text: str


@app.get("/")
def home():
    return FileResponse(PAGE)


@app.post("/chat")
def chat(message: Message, x_assistant: str = Header(None)):
    if x_assistant != "1":   # stops other websites from sending commands
        raise HTTPException(status_code=403)
    with lock:
        return {"reply": bot.brain.think(message.text.strip())}


@app.get("/reminders")
def reminders():
    due = []
    while outbox:
        due.append(outbox.pop(0))
    return {"messages": due}