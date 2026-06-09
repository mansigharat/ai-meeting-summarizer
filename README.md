# AI Meeting Summarizer

An AI-powered backend tool that automatically summarizes meeting transcripts or audio recordings using Google Gemini API and OpenAI Whisper.

## What it does

- Accepts meeting transcript as text or audio file
- Transcribes audio to text using OpenAI Whisper
- Sends transcript to Gemini AI for structured summarization
- Returns summary, key decisions, action items, follow ups, and topics discussed

## Tech Stack

- Python 3.11
- FastAPI
- Google Gemini API
- OpenAI Whisper
- Uvicorn

## Project Structure

```
ai-meeting-summarizer/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── summarizer.py
│   └── transcriber.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository
```
git clone https://github.com/mansigharat/ai-meeting-summarizer.git
cd ai-meeting-summarizer
```

2. Create virtual environment
```
py -3.11 -m venv venv
venv\Scripts\activate
```

3. Install dependencies
```
pip install -r requirements.txt
```

4. Create a `.env` file in the root folder
```
GEMINI_API_KEY=your_gemini_api_key_here
```

5. Run the server
```
uvicorn app.main:app --reload
```

6. Open your browser and go to
```
http://localhost:8000/docs
```

## API Usage

### POST /summarize/text

Send a meeting transcript as plain text.

Request body:
```json
{
  "transcript": "John opened the meeting by discussing Q3 budget..."
}
```

Response:
```json
{
  "input_type": "text",
  "transcript": "John opened the meeting...",
  "result": {
    "status": "success",
    "summary": "SUMMARY:\n...\nKEY DECISIONS:\n...\nACTION ITEMS:\n..."
  }
}
```

### POST /summarize/audio

Upload an audio file and get a structured summary.

- Accepts: .mp3, .wav, .m4a
- Transcribes audio using Whisper then summarizes with Gemini

## Environment Variables

| Variable | Description |
|----------|-------------|
| GEMINI_API_KEY | Your Google Gemini API key from aistudio.google.com |

## Author

mansigharat