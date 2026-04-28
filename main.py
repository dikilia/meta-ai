from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pydantic
import os
import httpx

app = FastAPI()

# Get a FREE API key from console.groq.com
GROQ_API_KEY = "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" 

class PromptSchema(pydantic.BaseModel):
    subject: str
    action: str
    environment: str
    style: str
    lighting: str
    camera: str
    mood: str
    quality: str
    negative: str = ""

@app.post("/generate-prompt")
async def generate_ai_prompt(data: PromptSchema):
    # System Instruction to force Meta AI alignment
    system_message = (
        "You are a Meta AI Prompt Architect. You take raw details and turn them into "
        "a single, descriptive, cinematic paragraph. Meta AI works best with flowing "
        "descriptions. Format: [Master Prompt] then [Negative Prompt tags]."
    )
    
    user_input = f"""
    Construct a prompt with:
    SUBJECT: {data.subject}
    ACTION: {data.action}
    ENVIRONMENT: {data.environment}
    STYLE: {data.style}
    LIGHTING: {data.lighting}
    CAMERA: {data.camera}
    MOOD: {data.mood}
    QUALITY: {data.quality}
    """

    async with httpx.AsyncClient() as client:
        response = await client.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_API_KEY}"},
            json={
                "model": "llama-3.3-70b-versatile",
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": user_input}
                ]
            }
        )
    
    res_data = response.json()
    return {"refined_prompt": res_data['choices'][0]['message']['content']}

@app.get("/", response_class=HTMLResponse)
async def index():
    return open("index.html").read()
