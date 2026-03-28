from fastapi import FastAPI, UploadFile, File, APIRouter
from dotenv import load_dotenv
from pathlib import Path
import os
from openai import OpenAI
import io

env_path = Path(__file__).parent.parent.parent / ".env" 
load_dotenv(dotenv_path=env_path)

app = FastAPI()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found in environment variables")
print(f"DEBUG: Using API Key: {api_key[:10]}...") # Only print the first 10 chars for safety

client = OpenAI(api_key=api_key)

router = APIRouter(prefix="/VoiceTranscribe", tags=["VoiceTranscribe"])

@router.post("/transcribe/")
async def transcribe_audio(file: UploadFile = File(...)):
    try:
        audio_bytes = await file.read()

        buffer = io.BytesIO(audio_bytes)
        buffer.name = file.filename

        response = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",  # better than whisper
            file=(file.filename, audio_bytes)
        )

        return {"text": response.text}

    except Exception as e:
        return {"error": str(e)}