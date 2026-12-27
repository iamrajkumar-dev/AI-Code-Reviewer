from fastapi.testclient import TestClient
from main import app

# Namma FastAPI app-ku oru virtual tester create panrom
client = TestClient(app)

# Test 1: Correct-a code anupina AI review varudha?


def test_review_code_success():
    response = client.post(
        "/review",
        json={"code": "let a = 5; console.log(a);", "language": "JavaScript"}
    )
    assert response.status_code == 200
    assert "review" in response.json()
    assert len(response.json()["review"]) > 0

# Test 2: Thappana / Empty data anupina Pydantic security guard thadukudha?


def test_review_code_invalid_input():
    response = client.post(
        "/review",
        json={"language": "JavaScript"}  # 'code' field missing!
    )
    assert response.status_code == 422  # Validation Error varanum
