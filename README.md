# Medical RAG Chatbot

AI-powered medical chatbot using:

- FastAPI
- Qdrant
- Sentence Transformers
- RAG
- LLM APIs

## Features

- PDF upload
- Semantic search
- Medical QA
- Source attribution
- Conversational memory

## Getting Started

### Prerequisites

- Python 3.11 or newer
- Docker installed (for running Qdrant locally)
- Gemini API key for the LLM backend

### Setup

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd medical_rag_chatbot
   ```

2. Create and activate a virtual environment:
   - Windows:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root with:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

### Run Qdrant

Start Qdrant locally on port `6333`:

```bash
docker run -p 6333:6333 qdrant/qdrant
```

### Run the backend

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Verify the backend is running:

- `http://localhost:8000/health`

### Run the frontend

Start the Streamlit UI:

```bash
streamlit run frontend/app.py
```

Open the UI in your browser:

- `http://localhost:8501`

### How to Use

- Upload a medical PDF from the Streamlit sidebar.
- Ask a medical question in the chat input.
- View source attributions and uploaded documents in the sidebar.

### Notes

- The backend automatically creates the Qdrant collection on startup.
- Streamlit expects the backend API at `http://localhost:8000`.
- If Qdrant is not running, the app will fail to connect when starting.
