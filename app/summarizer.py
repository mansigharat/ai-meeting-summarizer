import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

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
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return {
            "status": "success",
            "summary": response.choices[0].message.content
        }
    except Exception as e:
        return {
            "status": "error",
            "summary": f"Error during summarization: {str(e)}"
        }