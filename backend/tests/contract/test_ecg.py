from fastapi.testclient import TestClient
from httpx import Cookies
import pytest
import os

# Add the project root to the Python path
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from app.main import app
from app.models.ecg_signal import ECGSignal
from app.api.ecg import _current_signals # Import the in-memory storage for manipulation

# Use a shared TestClient instance to maintain state (like cookies) across requests
@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:
        yield c

@pytest.fixture(scope="module")
def authenticated_cookies(client: TestClient) -> Cookies:
    """Fixture to log in and get authentication cookies."""
    response = client.post("/api/auth/login", data={"username": "admin", "password": "admin"})
    assert response.status_code == 200
    return client.cookies

def test_upload_ecg_signal_success(client: TestClient, authenticated_cookies: Cookies):
    """
    Test successful ECG signal upload.
    """
    # A simple, valid ECG data file content
    file_content = b"1.0\n2.5\n-0.5\n"
    files = {"file": ("test_ecg.txt", file_content, "text/plain")}
    
    response = client.post("/api/ecg/upload", files=files, cookies=authenticated_cookies)
    
    assert response.status_code == 200
    data = response.json()
    assert data["filename"] == "test_ecg.txt"
    assert data["sampling_rate"] == 250
    assert data["data_points"] == 3

def test_get_current_ecg_signal_success(client: TestClient, authenticated_cookies: Cookies):
    """
    Test retrieving the current ECG signal after a successful upload.
    """
    # First, upload a signal to ensure there's something to retrieve
    file_content = b"10.0\n20.0\n30.0\n40.0\n"
    files = {"file": ("another_ecg.txt", file_content, "text/plain")}
    upload_response = client.post("/api/ecg/upload", files=files, cookies=authenticated_cookies)
    assert upload_response.status_code == 200

    # Now, try to get the current signal
    response = client.get("/api/ecg/current", cookies=authenticated_cookies)
    
    assert response.status_code == 200
    
    # Validate that the response can be parsed into the full ECGSignal model
    try:
        signal = ECGSignal.model_validate(response.json())
    except Exception as e:
        pytest.fail(f"Response JSON could not be validated as an ECGSignal model. Error: {e}")

    assert signal.filename == "another_ecg.txt"
    assert signal.sampling_rate == 250
    assert signal.data == [10.0, 20.0, 30.0, 40.0]
    assert signal.annotations == [] # Check that annotations field exists and is an empty list

def test_get_current_ecg_signal_not_found(client: TestClient):
    """
    Test retrieving a signal when none has been uploaded for a specific user.
    """
    # Use a new TestClient to simulate a completely fresh user with no cookies
    with TestClient(app) as new_client:
        # Log in as a new user to get a distinct session
        login_response = new_client.post("/api/auth/login", data={"username": "new_user_3", "password": "password"})
        assert login_response.status_code == 200
        
        # Attempt to get data, expecting a 404, as this user has uploaded nothing.
        response = new_client.get("/api/ecg/current")
        assert response.status_code == 404
        assert response.json()["detail"] == "No ECG signal has been uploaded for the current session."

def test_upload_ecg_signal_unauthenticated():
    """
    Test that uploading a signal without authentication fails.
    """
    # Use a new TestClient to ensure no cookies are present
    with TestClient(app) as unauthenticated_client:
        file_content = b"1.0\n"
        files = {"file": ("unauth_ecg.txt", file_content, "text/plain")}
        
        # Make the request without cookies
        response = unauthenticated_client.post("/api/ecg/upload", files=files)
        
        assert response.status_code == 401
        assert response.json()["detail"] == "Not authenticated"

def test_upload_invalid_file_type(client: TestClient, authenticated_cookies: Cookies):
    """
    Test uploading a file that is not a .txt file.
    """
    file_content = b"some image data"
    files = {"file": ("image.jpg", file_content, "image/jpeg")}
    
    response = client.post("/api/ecg/upload", files=files, cookies=authenticated_cookies)
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid file type. Only .txt files are accepted."

def test_upload_malformed_data(client: TestClient, authenticated_cookies: Cookies):
    """
    Test uploading a .txt file with content that cannot be parsed as floats.
    """
    file_content = b"1.0\nthis is not a number\n3.0\n"
    files = {"file": ("malformed.txt", file_content, "text/plain")}
    
    response = client.post("/api/ecg/upload", files=files, cookies=authenticated_cookies)
    
    assert response.status_code == 422
    assert "Failed to parse file" in response.json()["detail"]
