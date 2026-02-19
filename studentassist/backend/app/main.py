from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import query, learning_path, health

app = FastAPI(
    title="AI Teaching Assistant API",
    description="An AI-powered teaching assistant with query understanding and adaptive learning path recommendations.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(query.router, prefix="/api", tags=["Query Understanding"])
app.include_router(learning_path.router, prefix="/api", tags=["Learning Path"])

@app.get("/")
def root():
    return {"message": "AI Teaching Assistant API is running 🚀"}