import whisper
import os

model = whisper.load_model("base")

def transcribe_audio(file_path: str) -> str:
    try:
        if not os.path.exists(file_path):
            return f"Error: File not found at {file_path}"
        
        result = model.transcribe(file_path)
        return result["text"]
    
    except Exception as e:
        return f"Error during transcription: {str(e)}"

def transcribe_text(text: str) -> str:
    return text.strip()