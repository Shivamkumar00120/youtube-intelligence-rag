# YouTube Intelligence RAG

An AI-powered YouTube video understanding platform that allows users to process YouTube videos, ask questions about their content, and receive context-aware answers with timestamp-based source citations.

Built using Retrieval-Augmented Generation (RAG), LangChain, FAISS, FastAPI, React, and OpenRouter.

## Features

- **YouTube Transcript Ingestion:** Extract video transcripts using Supadata.
- **Intelligent Text Chunking:** Split transcripts into manageable, overlapping chunks.
- **Semantic Search:** Generate embeddings using Sentence Transformers.
- **Vector Database:** Store and retrieve transcript chunks using FAISS.
- **Advanced Retrieval:** Hybrid retrieval, multi-query search, query rewriting, MMR, and reranking.
- **AI-Powered Answers:** Generate context-aware responses using an LLM through OpenRouter.
- **Source Citations:** Display timestamp-based references to relevant video segments.
- **Interactive Video Player:** Preview processed YouTube videos directly in the application.
- **Evaluation:** Evaluate retrieval and answer quality using ranking, relevance, and citation metrics.
- **Full-Stack Application:** React frontend integrated with a FastAPI backend.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| LLM Integration | LangChain, OpenRouter |
| Transcript Extraction | Supadata API |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Retrieval | Hybrid Search, BM25, MMR, RRF |
| Reranking | FlashRank |
| API Communication | Axios |

## Architecture

```text
                 YouTube Video URL
                         |
                         v
                FastAPI Backend
                         |
                         v
                Supadata Transcript
                         |
                         v
                 Transcript Cleaning
                         |
                         v
                  Text Chunking
                         |
                         v
               Sentence Transformers
                         |
                         v
                  FAISS Vector Store
                         |
                         v
                   User Question
                         |
                         v
                 Query Processing
                         |
                         v
               Hybrid Retrieval
                         |
                         v
                    Reranking
                         |
                         v
                 Context Building
                         |
                         v
                 OpenRouter LLM
                         |
                         v
              Grounded AI Answer
                         |
                         v
                Timestamp Citations
```

## Project Structure

```text
youtube-intelligence-rag/
|
|-- backend/
|   |-- app/
|       |-- api/
|       |-- core/
|       |-- evaluation/
|       |-- generation/
|       |-- indexing/
|       |-- ingestion/
|       |-- retrieval/
|       |-- schemas/
|       |-- services/
|       |-- main.py
|
|-- frontend/
|   |-- public/
|   |-- src/
|       |-- components/
|       |-- pages/
|       |-- services/
|       |-- utils/
|
|-- data/
|-- notebooks/
|-- .env.example
|-- .gitignore
|-- requirements.txt
|-- README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/youtube-intelligence-rag.git
cd youtube-intelligence-rag
```

### 2. Set up the Python environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your own API credentials:

```env
LLM_PROVIDER=openrouter
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openrouter/free

TRANSCRIPT_PROVIDER=supadata
SUPADATA_API_KEY=your_supadata_api_key

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
VECTOR_STORE=faiss
```

Never commit your actual `.env` file.

### 4. Start the backend

From the project root:

```bash
python -m uvicorn backend.app.main:app --reload
```

Backend API:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

## Application Workflow

1. Paste a YouTube video URL.
2. Process the video transcript.
3. Extract and clean transcript segments.
4. Generate chunks and embeddings.
5. Store embeddings in FAISS.
6. Ask questions about the processed video.
7. Retrieve relevant transcript chunks.
8. Generate an AI response using the retrieved context.
9. View source citations and timestamps.

## Evaluation

The project includes evaluation components for:

- Precision@K
- Recall@K
- Mean Reciprocal Rank (MRR)
- Normalized Discounted Cumulative Gain (NDCG)
- Token-level F1
- Citation validity and coverage
- Response latency

## Future Improvements

- Click-to-seek timestamp synchronization.
- Conversation history and memory.
- Support for multiple videos in a single knowledge base.
- User authentication.
- Cloud deployment.
- Improved RAG evaluation and hallucination detection.

## Author

**Shivam Kumar**

B.Tech, Electronics and Communication Engineering

GitHub: https://github.com/Shivamkumar00120
---

If you find this project useful, consider giving the repository a star!