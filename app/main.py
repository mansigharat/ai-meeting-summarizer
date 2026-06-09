from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from app.transcriber import transcribe_audio, transcribe_text
from app.summarizer import summarize_meeting
import shutil
import os

app = FastAPI(title="AI Meeting Summarizer")

class TranscriptRequest(BaseModel):
    transcript: str

@app.get("/")
def root():
    return {"message": "AI Meeting Summarizer is running"}

@app.post("/summarize/text")
def summarize_from_text(request: TranscriptRequest):
    transcript = transcribe_text(request.transcript)
    if not transcript:
        return {"error": "Transcript is empty"}
    result = summarize_meeting(transcript)
    return {
        "input_type": "text",
        "transcript": transcript,
        "result": result
    }

@app.post("/summarize/audio")
async def summarize_from_audio(file: UploadFile = File(...)):
    temp_path = f"temp_{file.filename}"
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        transcript = transcribe_audio(temp_path)
        if transcript.startswith("Error"):
            return {"error": transcript}
        result = summarize_meeting(transcript)
        return {
            "input_type": "audio",
            "transcript": transcript,
            "result": result
        }
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)