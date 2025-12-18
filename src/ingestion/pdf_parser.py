import io
import requests
from pypdf import PdfReader
from loguru import logger
from typing import Optional

class PDFParser:
    def __init__(self):
        pass

    def parse_from_file(self, file_path: str) -> Optional[str]:
        """
        Extract text from a local PDF file.
        
        Args:
            file_path (str): Path to the PDF file.
            
        Returns:
            Optional[str]: Extracted text or None if failed.
        """
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"Error parsing PDF file {file_path}: {e}")
            return None

    def parse_from_url(self, url: str) -> Optional[str]:
        """
        Download and extract text from a PDF URL.
        
        Args:
            url (str): URL of the PDF.
            
        Returns:
            Optional[str]: Extracted text or None if failed.
        """
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            with io.BytesIO(response.content) as f:
                reader = PdfReader(f)
                text = ""
                for page in reader.pages:
                    text += page.extract_text() + "\n"
            return text
        except Exception as e:
            logger.error(f"Error parsing PDF from URL {url}: {e}")
            return None

if __name__ == "__main__":
    # Example usage
    parser = PDFParser()
    # Replace with a valid local path or URL for testing
    # print(parser.parse_from_file("sample.pdf"))
