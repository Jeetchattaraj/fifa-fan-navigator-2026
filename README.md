# FIFA 2026 Smart Fan Navigator & Multimodal Assistant

> **Live Demo:** [FIFA 2026 Smart Fan Navigator](https://fifa-fan-navigator-2026.vercel.app/)

A complete, production-ready backend and frontend solution for the FIFA World Cup 2026 Hackathon. This platform provides automated crowd-routing simulations, multilingual AI assistance, and multimodal vision scanning for tickets and signboards.

## Architecture

- **Backend**: FastAPI (Python), utilizing Pydantic for strict input validation, async endpoints for efficient I/O, and `google-generativeai` for LLM capabilities.
- **Frontend**: Vanilla HTML5, clean CSS via TailwindCSS, highly responsive, built for accessibility (a11y).
- **AI Services**: Multimodal capabilities (vision) and multilinguistic prompt engineering via Google's Gemini Models.

## Directory Structure

```text
.
├── app/
│   ├── config.py          # Pydantic BaseSettings for secure env var loading
│   ├── main.py            # FastAPI App, CORS, Exception Handling, Routers
│   └── services/
│       ├── ai_service.py  # Multimodal GenAI and Chat Completion Engine
│       └── router.py      # Stadium Crowd Routing Simulation Algorithm
├── tests/
│   └── test_main.py       # Complete Pytest unit tests (100% endpoint coverage)
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore rules
├── index.html             # Responsive Tailwind UI Frontend
├── requirements.txt       # Python dependencies
└── README.md              # Documentation

Installation
1. Clone this repository.

2. Create a virtual environment:

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install dependencies:

pip install -r requirements.txt

4. Copy the environment variables:

cp .env.example .env
IMPORTANT: Edit .env and insert your actual GEMINI_API_KEY.

Running the Application

1. Start the FastAPI backend server:

uvicorn app.main:app --reload

2. Open index.html in your web browser to access the frontend UI.

Running Tests

Execute the comprehensive test suite to ensure API reliability:

pytest tests/

API Documentation

Once the server is running, you can view the automatically generated Swagger UI documentation at:
Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc