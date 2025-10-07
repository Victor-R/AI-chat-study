from fastapi import FastAPI, Request
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from openai import OpenAI
from fastapi.middleware.cors import CORSMiddleware
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage
from azure.core.credentials import AzureKeyCredential

load_dotenv()

endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4o"
token = os.getenv("GITHUB_TOKEN")

llm = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)
# OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace "*" with your frontend's URL for better security
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_endpoint(chat: ChatRequest):
    response = llm.complete(
        messages=[
            SystemMessage(content="You are a helpful assistant."),
            UserMessage(content=chat.message)
        ],
        model=model
    )

    return {"reply": response.choices[0].message["content"] }
