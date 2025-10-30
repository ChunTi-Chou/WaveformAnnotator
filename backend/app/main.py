from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, ecg

app = FastAPI(
    title="ECG Waveform Annotator API",
    description="RESTful API for uploading, visualizing, and annotating ECG time-series data",
    version="1.0.0",
)

# Configure CORS to allow frontend to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port and common React port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(ecg.router)

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "ok"}

