import os
import tempfile

# isolated test database, set before the app is imported
os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mkdtemp()}/test.db"

from fastapi.testclient import TestClient

from backend.main import app


def test_crud_and_errors():
    with TestClient(app) as client:
        created = client.post("/issues", json={"title": "Login fails"})
        assert created.status_code == 201
        url = f"/issues/{created.json()['id']}"
        assert client.get(url).json()["status"] == "open"
        assert len(client.get("/issues?q=login").json()) == 1
        assert client.post("/issues", json={"title": "  "}).status_code == 422
        assert client.post("/issues", json={"title": "x", "status": "closed"}).status_code == 422
        assert client.patch(url, json={"status": "closed"}).status_code == 409
        assert client.patch(url, json={"status": "in_progress"}).status_code == 200
        assert client.delete(url).status_code == 204
        assert client.get(url).status_code == 404


def test_pages():
    with TestClient(app) as client:
        issue = client.post("/issues", json={"title": "<b>Page test</b>"}).json()
        for url in ["/", "/new", f"/view/{issue['id']}", f"/edit/{issue['id']}", "/static/app.js"]:
            assert client.get(url).status_code == 200
        assert "<b>Page test" not in client.get("/").text
        assert "No issues found" in client.get("/?q=nothing-here").text
        assert client.get("/view/999999").status_code == 404
