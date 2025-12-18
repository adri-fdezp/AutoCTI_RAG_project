import pytest
from src.ingestion.pdf_parser import PDFParser
import io

def test_pdf_parser_initialization():
    parser = PDFParser()
    assert isinstance(parser, PDFParser)

def test_pdf_parser_parse_url_mock(mocker):
    # Mock requests.get and PdfReader
    mock_response = mocker.Mock()
    mock_response.content = b"%PDF-1.4 mock content"
    mock_response.raise_for_status = mocker.Mock()
    
    mocker.patch("requests.get", return_value=mock_response)
    
    # Mock PdfReader
    mock_reader = mocker.Mock()
    mock_page = mocker.Mock()
    mock_page.extract_text.return_value = "Mock PDF Content"
    mock_reader.pages = [mock_page]
    
    mocker.patch("src.ingestion.pdf_parser.PdfReader", return_value=mock_reader)
    
    parser = PDFParser()
    text = parser.parse_from_url("http://example.com/doc.pdf")
    
    assert "Mock PDF Content" in text
