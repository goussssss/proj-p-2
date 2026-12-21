"""behave setup: runs once before all the scenarios."""
from fastapi.testclient import TestClient

from app.main import app


def before_all(context):
    """Create one test client that every scenario uses."""
    context.client = TestClient(app)