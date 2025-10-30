"""Security and authentication utilities."""


def verify_credentials(username: str, password: str) -> bool:
    """Verify user credentials (hardcoded admin/admin for MVP)."""
    return username == "admin" and password == "admin"

