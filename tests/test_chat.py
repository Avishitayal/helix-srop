from fastapi.testclient import (
    TestClient,
)

from app.main import app


client = TestClient(app)


def test_create_session():

    response = client.post(
        "/v1/sessions",
        json={
            "user_id": "test_user",
            "plan_tier": "pro",
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert "session_id" in data