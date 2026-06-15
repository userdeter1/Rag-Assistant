import io
import pytest
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch, MagicMock

client = TestClient(app)

def create_dummy_pdf() -> bytes:
    # A minimal valid PDF file structure
    return b"%PDF-1.4\n1 0 obj\n<< /Type /Catalog /Pages 2 0 R >>\nendobj\n2 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n3 0 obj\n<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>\nendobj\n4 0 obj\n<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>\nendobj\n5 0 obj\n<< /Length 44 >>\nstream\nBT\n/F1 24 Tf\n100 700 Td\n(Hello World) Tj\nET\nendstream\nendobj\nxref\n0 6\n0000000000 65535 f \n0000000009 00000 n \n0000000058 00000 n \n0000000115 00000 n \n0000000244 00000 n \n0000000332 00000 n \ntrailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n427\n%%EOF"

def test_index_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "ok"}

@patch("app.services.index_service.OpenAILikeEmbedder")
@patch("app.services.index_service.chromadb.PersistentClient")
def test_index_documents_success(mock_persistent_client, mock_embedder_class):
    # Mock Chroma
    mock_collection = MagicMock()
    mock_client_instance = MagicMock()
    mock_client_instance.get_or_create_collection.return_value = mock_collection
    mock_persistent_client.return_value = mock_client_instance
    
    # Mock Embedder
    mock_embedder_instance = MagicMock()
    mock_embedder_instance.get_embedding.return_value = [0.1, 0.2, 0.3]
    mock_embedder_class.return_value = mock_embedder_instance

    pdf_bytes = create_dummy_pdf()
    
    # Test uploading two files at once
    files = [
        ("files", ("test1.pdf", pdf_bytes, "application/pdf")),
        ("files", ("test2.pdf", pdf_bytes, "application/pdf"))
    ]
    
    response = client.post("/index/", files=files)
    
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["chunks"] > 0
    
    # Verify chroma collection was called
    assert mock_collection.add.called
    
def test_index_documents_invalid_file():
    # Test with non-PDF text file to trigger extraction failure
    files = [
        ("files", ("test.txt", b"just some text", "text/plain"))
    ]
    response = client.post("/index/", files=files)
    
    # Depending on how PyPDF2 handles non-pdfs, it might raise a 500 error from PyPDF2 exception
    # or 400 if it reads empty pages. In either case, it shouldn't be a 200 success.
    assert response.status_code in (400, 500)
