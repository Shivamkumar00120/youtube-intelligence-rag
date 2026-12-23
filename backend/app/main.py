
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.routes import ingestion
from backend.app.api.routes import chat, healthy, knowledge_bases


app = FastAPI(
    title="YouTube Intelligence API",
    description=(
        "AI-powered YouTube transcript question-answering "
        "using Retrieval Augmented Generation."
    ),
    version="1.0.0"
)


# CORS configuration for local frontend development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8501",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"],
)


# Existing routes
app.include_router(healthy.router)
app.include_router(chat.router)
app.include_router(ingestion.router)

# Knowledge-base routes
app.include_router(knowledge_bases.router)
