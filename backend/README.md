# ECG Waveform Annotator - Backend

This directory contains the Python FastAPI backend for the ECG Waveform Annotator.

## Setup

1.  **Create a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Running the server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.
Interactive API documentation (Swagger UI) will be at `http://localhost:8000/docs`.
