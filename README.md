
# Tavor Trail Gear – AI Customer Support Assistant

A multilingual RAG-based customer support assistant that answers questions using English and Hebrew documents.

## Tech Stack

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Google Gemini
- Uvicorn

## Features

- Supports English and Hebrew questions.
- Retrieves information from English and Hebrew documents.
- Supports cross-language retrieval.
- Generates answers using retrieved context.
- Returns source documents.
- Handles questions with unavailable information.

## Project Structure

```text
matat-ai-assitant/
├── documents/
├── src/
│   ├── ingest.py
│   ├── chunking.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── retrieval.py
│   ├── generator.py
│   └── main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd matat-ai-assitant
```

**2. Install dependencies**

```bash
uv sync
```

Or, if using requirements.txt:

```bash
uv pip install -r requirements.txt
```

**3. Configure environment variables**

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

**4. Generate embeddings and store documents**

```bash
uv run python -m src.vector_store
```

**5. Run the API**

```bash
uv run uvicorn src.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoint

`POST /ask`

Example request:

```json
{
  "question": "How much does it cost to replace a zipper?"
}
```

The response includes:
- `answer`: Generated answer.
- `answerable`: Whether the information is available.
- `sources`: Retrieved document passages.


## Design Decisions

- Used multilingual Sentence Transformers to support English and Hebrew retrieval.
- Used ChromaDB for vector storage and semantic search.
- Used Gemini to generate answers based on retrieved context.
- Used paragraph-based chunking to preserve Markdown tables.



## Frontend Preview

Here is a preview of the Tavor Trail Gear AI Customer Support Assistant.

![Tavor Trail Gear AI Assistant](screenshots/frontend.png)

