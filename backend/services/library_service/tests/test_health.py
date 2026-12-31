from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.api.routes import health
from app.main import create_app


def test_isolated_database():
    app = create_app()
    with TestClient(app) as client:
        with app.state.engine.connect() as db:
            assert db.scalar(text("SELECT current_database()")) == "rag_test"
            assert db.scalar(text("SELECT current_user")) == "rag_app"
            assert db.scalar(text("SELECT '[1,2]'::vector <=> '[1,2]'::vector")) < 1e-6
        result = client.get("/health")
        assert result.status_code == 200
        assert result.json() == {"ready": True, "configured": False}


def test_storage_failure(monkeypatch):
    def offline(engine):
        raise SQLAlchemyError("private details")

    monkeypatch.setattr(health, "is_ready", offline)
    with TestClient(create_app()) as client:
        result = client.get("/health")
        assert result.status_code == 503
        assert result.json() == {"ready": False, "configured": False}
