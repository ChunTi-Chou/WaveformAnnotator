import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    """
    Provides a TestClient instance with a clean state for each test.
    """
    with TestClient(app) as c:
        yield c

def test_login_success(client: TestClient):
    """
    Test successful login with correct credentials.
    A session cookie should be set.
    """
    response = client.post("/api/auth/login", data={"username": "admin", "password": "admin"})
    assert response.status_code == 200
    assert response.json() == {"message": "Login successful"}
    assert "session_id" in response.cookies

def test_login_failure(client: TestClient):
    """
    Test login failure with incorrect credentials.
    No session cookie should be set.
    """
    response = client.post("/api/auth/login", data={"username": "wronguser", "password": "wrongpassword"})
    assert response.status_code == 401
    assert "session_id" not in response.cookies

def test_status_authenticated(client: TestClient):
    """
    Test the /status endpoint for an authenticated user.
    It should return the user's information.
    """
    # First, log in to set the session cookie on the client
    client.post("/api/auth/login", data={"username": "admin", "password": "admin"})
    
    # Then, make a request to the status endpoint. The client will automatically send the cookie.
    status_response = client.get("/api/auth/status")
    assert status_response.status_code == 200
    assert status_response.json() == {"username": "admin", "email": None}

def test_status_unauthenticated(client: TestClient):
    """
    Test the /status endpoint for an unauthenticated user.
    It should return a 401 Unauthorized error.
    """
    response = client.get("/api/auth/status")
    assert response.status_code == 401

def test_logout(client: TestClient):
    """
    Test the /logout endpoint.
    It should clear the session, making subsequent requests unauthorized.
    """
    # First, log in to establish a session
    client.post("/api/auth/login", data={"username": "admin", "password": "admin"})

    # Verify we are logged in
    status_before_logout = client.get("/api/auth/status")
    assert status_before_logout.status_code == 200

    # Then, log out
    logout_response = client.post("/api/auth/logout")
    assert logout_response.status_code == 200
    assert logout_response.json() == {"message": "Logout successful"}
    
    # The session cookie should now be invalid or gone.
    # Verify that a subsequent request to a protected endpoint fails.
    status_after_logout = client.get("/api/auth/status")
    assert status_after_logout.status_code == 401

