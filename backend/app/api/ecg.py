from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, status, Response
from fastapi.responses import JSONResponse
from typing import Dict
import os

from app.api.dependencies import get_current_user_session
from app.models.session import Session
from app.models.ecg_signal import ECGSignal, ECGSignalPublic
from app.services.ecg_parser import parse_ecg_data, ECGParsingError

router = APIRouter(prefix="/api/ecg", tags=["ECG"])

# In-memory storage for the current ECG signal, keyed by username.
# This is a simple solution for the MVP. In a real-world application,
# this would be replaced by a database or a distributed cache like Redis.
_current_signals: Dict[str, ECGSignal] = {}

@router.post("/upload", response_model=ECGSignalPublic)
async def upload_ecg_signal(
    session: Session = Depends(get_current_user_session),
    file: UploadFile = File(...),
):
    """
    Uploads a .txt file, parses it, and stores it as the user's current ECG signal.
    """
    if not file.filename or not file.filename.endswith(".txt"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid file type. Only .txt files are accepted.",
        )

    try:
        contents = await file.read()
        data = parse_ecg_data(contents)
    except ECGParsingError as e:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Failed to parse file: {e}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {e}",
        )

    signal = ECGSignal(
        filename=file.filename,
        sampling_rate=250,  # Defaulting to 250 Hz as per spec.
        data=data,
    )
    
    _current_signals[session.username] = signal
    
    return ECGSignalPublic(
        filename=signal.filename,
        sampling_rate=signal.sampling_rate,
        data_points=len(signal.data)
    )

@router.get("/current", response_model=ECGSignal)
async def get_current_ecg_signal(session: Session = Depends(get_current_user_session)):
    """
    Retrieves the currently loaded ECG signal, including all data points,
    for the authenticated user.
    """
    signal = _current_signals.get(session.username)
    if not signal:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No ECG signal has been uploaded for the current session.",
        )
    return signal


@router.get("/example", response_model=ECGSignal)
async def get_example_ecg_signal(session: Session = Depends(get_current_user_session)):
    """
    Loads and returns the example ECG signal from the static directory.
    This allows users to quickly try out the application without uploading their own data.
    """
    # Construct the path to the example file
    current_dir = os.path.dirname(os.path.abspath(__file__))
    example_path = os.path.join(current_dir, "..", "static", "example.txt")
    
    try:
        with open(example_path, "rb") as f:
            contents = f.read()
        data = parse_ecg_data(contents)
    except FileNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Example ECG file not found.",
        )
    except ECGParsingError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to parse example file: {e}",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {e}",
        )
    
    signal = ECGSignal(
        filename="example.txt",
        sampling_rate=250,
        data=data,
    )
    
    # Store it as the current signal for this user
    _current_signals[session.username] = signal
    
    return signal

