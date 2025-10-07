from fastapi import FastAPI, Request
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

llm = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(chat: ChatRequest):
    response = llm.ChatCompletion.create(
        model="gpt-5-mini",
        messages=[{"role": "user", "content": chat.message}]
    )
    reply = response.choices[0].message["content"]
    return {"reply": reply}