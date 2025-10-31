from fastapi import FastAPI, Request
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

# Update to use DeepSeek model
pipe = pipeline("text-generation", model="Qwen/Qwen3-1.7B", device=0, max_new_tokens=512, temperature=0.7, top_p=0.9, top_k=50, repetition_penalty=1.2)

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
    messages = [
        {"role": "system", "content": "You are a friendly and helpful assistant. Respond directly and clearly to the user's message."},
        {"role": "user", "content": chat.message},
    ]
    response = pipe(messages)

    print(response)

    assistant_reply = response[0]['generated_text'][-1]['content']

    assistant_reply = assistant_reply.split('</think>', 1)[-1].strip()


           
    return {"reply": assistant_reply}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
