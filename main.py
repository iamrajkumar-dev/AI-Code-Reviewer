import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from dotenv import load_dotenv

# 1. .env file-la irukura API key-a load panrom
load_dotenv()

# 2. FastAPI app & Gemini AI client-a start panrom
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Ella frontend URLs-ayum allow pannum
    allow_methods=["*"],
    allow_headers=["*"],
)
client = genai.Client()

# 3. Frontend-la irundhu vara data epdi irukanum nu rule podrom (TypeScript interface madhiri)


class CodeRequest(BaseModel):
    code: str
    language: str = "JavaScript"

# 4. Namma API Endpoint (POST request)


@app.post("/review")
def review_code(request: CodeRequest):
    prompt = f"""
    You are a senior developer. Review this {request.language} code.
    1. Explain what it does in 1 simple line.
    2. Find any bugs or improvements.
    
    Code:
    {request.code}
    """

    # Gemini AI-ku prompt anuppi response vaangrom
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )

    return {"review": response.text}
