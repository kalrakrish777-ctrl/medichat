# MediChat - AI Symptom Triage Bot

An AI-powered symptom triage chatbot that helps users assess their symptoms and provides structured recommendations. Built for the BuunieX Hackathon.

## Features

- **Natural Language Symptom Input**: Describe symptoms in your own words
- **4-Level Triage System**: Emergency, Urgent, Non-Urgent, Self-Care
- **Structured Assessment Cards**: Clear display of conditions, recommendations, and red flags
- **Emergency Alerts**: Immediate warnings for life-threatening situations
- **Conversation History**: Multi-turn conversations for follow-up questions
- **Medical Disclaimer**: Always visible to ensure responsible use

## Tech Stack

- **Backend**: Python FastAPI + SQLAlchemy + SQLite
- **Frontend**: React + TypeScript + Tailwind CSS
- **AI**: OpenAI GPT-4o-mini with Structured Outputs

## Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env file with your OpenAI API key
echo "OPENAI_API_KEY=your-key-here" > .env

# Start the server
python run.py
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at http://localhost:5173 and proxy API requests to the backend at http://localhost:8000.

## API Endpoints

- `POST /api/chat` - Send symptoms and receive triage assessment
- `GET /api/sessions` - List all chat sessions
- `GET /api/history/{session_id}` - Get conversation history

## Important Note

MediChat is for informational purposes only and does not constitute medical advice. Always consult a healthcare professional for medical concerns.
