
from fastapi.testclient import TestClient
from app.main import app
import app.main as backend


client = TestClient(app)


# TC-01: Server status
def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


# TC-02: Valid question
def test_ask_question(monkeypatch):

    monkeypatch.setattr(
        backend,
        "generate_answer",
        lambda question: "Employees receive 24 paid leaves."
    )

    response = client.post(
        "/ask",
        json={"question": "How many paid leaves?"}
    )

    assert response.status_code == 200
    assert "24" in response.json()["answer"]


# TC-03: Empty question
def test_empty_question():

    response = client.post(
        "/ask",
        json={"question": ""}
    )

    assert response.status_code == 422


# TC-04: Whitespace question
def test_whitespace_question():

    response = client.post(
        "/ask",
        json={"question": "   "}
    )

    assert response.status_code == 400


# TC-05: Unsupported file
def test_invalid_file():

    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.txt",
                b"Sample text",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


# TC-06: Invalid PDF
def test_invalid_pdf():

    response = client.post(
        "/upload",
        files={
            "file": (
                "sample.pdf",
                b"Invalid PDF content",
                "application/pdf"
            )
        }
    )

    assert response.status_code == 400
