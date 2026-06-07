from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import learning_priority, personalized_digest, skill_gap

app = FastAPI(
    title=settings.app_title,
    version=settings.app_version,
    description=(
        "Career insights API powered by local Ollama. "
        "Analyze skill gaps, prioritize learning, and get personalized career briefings."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(skill_gap.router, prefix="/api/v1")
app.include_router(learning_priority.router, prefix="/api/v1")
app.include_router(personalized_digest.router, prefix="/api/v1")


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "ollama_model": settings.ollama_model,
        "ollama_base_url": settings.ollama_base_url,
    }
