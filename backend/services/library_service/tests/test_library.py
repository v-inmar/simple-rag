import io
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
import pytest
import tiktoken
from docx import Document
from fastapi.testclient import TestClient
from pypdf import PdfWriter
from pypdf.generic import DictionaryObject, NameObject, DecodedStreamObject

from app.infrastructure.extract import chunks
from app.repositories.library import LibraryRepository
from shared.errors import Problem
from tests import serve
from tests.serve import embed

pytestmark = pytest.mark.skipif(os.getenv("PGDATABASE") != "rag_test", reason="Requires isolated Compose database")


@pytest.fixture
def client():
    from tests.serve import app
    with TestClient(app) as api:
        with app.state.engine.begin() as db:
            assert db.scalar(text("SELECT current_database()")) == "rag_test"
            db.execute(text("DELETE FROM documents"))
        yield api
        with app.state.engine.begin() as db:
            db.execute(text("DELETE FROM documents"))


@pytest.fixture
def storage(client):
    return LibraryRepository(client.app.state.engine)


def pdf(blank=False, encrypted=False):
    writer = PdfWriter()
    writer.add_blank_page(200, 200)
    if not blank:
        page = writer.add_blank_page(200, 200)
        font = DictionaryObject({NameObject("/Type"):NameObject("/Font"),
            NameObject("/Subtype"):NameObject("/Type1"), NameObject("/BaseFont"):NameObject("/Helvetica")})
        page[NameObject("/Resources")] = DictionaryObject({NameObject("/Font"):
            DictionaryObject({NameObject("/F"):font})})
        stream = DecodedStreamObject()
        stream.set_data(b"BT /F 12 Tf 10 100 Td (Project starts in April) Tj ET")
        page[NameObject("/Contents")] = stream
    if encrypted:
        writer.encrypt("synthetic")
    out = io.BytesIO()
    writer.write(out)
    return out.getvalue()


def docx():
    doc = Document()
    doc.add_paragraph("April")
    doc.add_table(rows=1, cols=1).cell(0,0).text = "Launch"
    out = io.BytesIO()
    doc.save(out)
    return out.getvalue()


def upload(client, name, data):
    return client.post("/documents", files={"file":(name,data)})


def test_formats_and_deletion(client, storage):
    assert client.post("/retrieve", json={"question":"anything"}).json() == {"passages": []}
    for name, content in [("book.pdf",pdf()),("book.docx",docx()),("book.MD","# April"),("book.txt","April")]:
        result = upload(client, name, content)
        assert result.status_code == 201, result.text
        doc = result.json()
        assert doc["chunk_count"] == 1
        assert client.get("/documents").json()["documents"] == [doc]
        cite = client.post("/retrieve",json={"question":"What begins?"}).json()["passages"][0]
        assert set(cite) == {"page", "filename", "content", "document_id"}
        assert cite["page"] == (2 if name.endswith("pdf") else None)
        assert "April" in cite["content"]
        if name.endswith("docx"):
            assert "Launch" in cite["content"]
        assert client.delete("/documents/"+doc["id"]).status_code == 204
        assert client.delete("/documents/"+doc["id"]).status_code == 404
        assert storage.search("April", embed(["April"])[0]) == []


def test_rejections(client, storage):
    for name, content, status in [
        ("scan.pdf",pdf(True),422),("private.pdf",pdf(encrypted=True),422),
        ("bad.docx",b"bad",422),("blank.txt",b"",422),("bad.exe",b"bad",415),
        ("bad.txt",b"\xff",422),("oversize.txt",b"a"*10_000_001,413)]:
        assert upload(client,name,content).status_code == status
    assert client.post("/documents",content=iter([b"."*5_100_000]*2)).status_code == 413
    assert client.post("/retrieve",json={"question":" "}).status_code == 422
    assert client.delete("/documents/foo").status_code == 422
    with client.app.state.slot:
        assert upload(client,"a.txt","April").status_code == 409
    assert storage.count() == 0
    assert upload(client,"limit.txt",b"April"+b" "*9_999_995).status_code == 201


def test_unicode_overlap():
    codec = tiktoken.get_encoding("cl100k_base")
    parts = list(chunks(("First  line\r\n\r\n" + " 🐋東京 café"*600).encode(), "txt"))
    assert parts[0]["content"].startswith("First line\n\n")
    for p in parts:
        assert p["token_count"] == len(codec.encode_ordinary(p["content"])) <= 512
        assert "\ufffd" not in p["content"]
    for a,b in zip(parts,parts[1:]):
        assert any(a["content"].endswith(b["content"][:n]) for n in range(10,65))


def test_rollback_and_retry(client, storage):
    before = set(Path("/tmp").iterdir())
    assert upload(client,"prior.txt","April").status_code == 201
    text = "sample "*30000
    with patch.object(serve, "embed", side_effect=Problem(503,"provider_unavailable","Retry")):
        assert upload(client,"retry.txt",text).status_code == 503
    assert storage.count() == 1
    assert set(Path("/tmp").iterdir()) == before
    assert upload(client,"retry.txt",text).json()["chunk_count"] > 64
    parts = list(chunks(b"April","txt"))
    with pytest.raises(IntegrityError):
        storage.publish("oops.txt","txt",parts+[dict(parts[0],token_count=0)],embed(["a","b"]))
    assert storage.count() == 2


def test_fusion_and_capacity(client, storage):
    def add(text):
        return storage.publish("same.txt","txt",list(chunks(text.encode(),"txt")),embed([text]))
    add("April")
    add("ZX997")
    v = embed(["begins"])[0]
    hits = storage.search("ZX997",v)
    assert [h["content"] for h in hits] == ["ZX997","April"]
    assert float(hits[0]["score"]) == pytest.approx(1/61 + 1/62)
    assert storage.search("begins",v)[0]["content"] == "April"
    assert len(storage.search("...",v)) == 2
    for i in range(97):
        add(str(i))
    with ThreadPoolExecutor(2) as pool:
        results = [pool.submit(add,"trial") for _ in range(2)]
        assert sum(isinstance(f.exception(),Problem) for f in results) == 1
    assert storage.count() == 100
    assert upload(client,"extra.txt","April").status_code == 409


def test_extraction_bounds(client, storage):
    import zipfile
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as data:
        for i in range(2049):
            data.writestr(str(i), "test")
    assert upload(client, "large.docx", archive.getvalue()).status_code == 413
    with patch("app.infrastructure.ingestion.subprocess.run", side_effect=subprocess.TimeoutExpired("parser",22)):
        assert upload(client,"slow.txt","test").status_code == 413
    assert storage.count() == 0

def test_question_embedding(client):
    with patch.object(serve, "embed", wraps=embed) as spy:
        assert client.post("/retrieve", json={"question": "test"}).json() == {"passages": []}
        spy.assert_not_called()
        assert upload(client, "test.txt", "April").status_code == 201
        spy.reset_mock()
        assert client.post("/retrieve", json={"question": " begins "}).status_code == 200
        spy.assert_called_once_with(["begins"])


def test_database_failure(client):
    from sqlalchemy.exc import OperationalError

    with patch.object(LibraryRepository, "documents", side_effect=OperationalError(
        "private query", {}, RuntimeError("private data")
    )):
        result = client.get("/documents")
    assert result.status_code == 503
    assert result.json()["error"]["code"] == "database_unavailable"
    assert "private" not in result.text
