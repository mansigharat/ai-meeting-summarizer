from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def summarize_meeting(transcript: str) -> dict:
    prompt = f"""
You are an expert meeting summarizer.
Analyze the following meeting transcript and provide structured output.

Return your summary in this exact format:

SUMMARY:
(2-3 sentence overview of the meeting)

KEY DECISIONS:
- decision 1
- decision 2

ACTION ITEMS:
- action item 1 (owner if mentioned)
- action item 2 (owner if mentioned)

FOLLOW UPS:
- follow up 1
- follow up 2

TOPICS DISCUSSED:
- topic 1
- topic 2

Meeting Transcript:
{transcript}
"""
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return {
            "status": "success",
            "summary": response.text
        }
    except Exception as e:
        return {
            "status": "error",
            "summary": f"Error during summarization: {str(e)}"
        }