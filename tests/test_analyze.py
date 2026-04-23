from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_analyze_with_upload_csv():
    csv_content = "date,description,amount\n2026-01-01,Uber Ride,100\n2026-01-02,Supermarket,250"
    response = client.post(
        "/analyze",
        files={"file": ("transactions.csv", csv_content, "text/csv")},
    )

    assert response.status_code == 200
    payload = response.json()
    assert len(payload["transactions"]) == 2
    assert payload["summary"]["transport"] == 100.0
    assert payload["summary"]["groceries"] == 250.0


def test_analyze_with_file_path(tmp_path: Path):
    csv_file = tmp_path / "transactions.csv"
    csv_file.write_text("date,description,amount\n2026-02-01,Netflix,300\n2026-02-02,Cafe Latte,150", encoding="utf-8")

    response = client.post("/analyze", data={"file_path": str(csv_file)})

    assert response.status_code == 200
    payload = response.json()
    assert len(payload["transactions"]) == 2
    assert payload["summary"]["entertainment"] == 300.0
    assert payload["summary"]["food"] == 150.0


def test_analyze_requires_input():
    response = client.post("/analyze")
    assert response.status_code == 400
    assert "Either file_path or upload must be provided." in response.json()["detail"]

