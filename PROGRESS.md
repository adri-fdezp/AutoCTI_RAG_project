# AutoCTI RAG Project - Progress Log

## Phase 1: Foundation & Ingestion
**Status**: In Progress
**Started**: 2025-12-18

### Objectives
- [x] Project Setup (Git, Dependency Manager, Docker)
- [x] Gold Stream Ingestion (RSS, PDF)
- [x] Signal Stream Ingestion (Reddit, Telegram)

### Log
- **2025-12-18**: Initialized Progress Log. Started Phase 1. Verified existing directory structure.
- **2025-12-18**: Decided to use `pip` + `requirements.txt` as Poetry was not found. Created `requirements.txt` and `README.md`.
- **2025-12-18**: Implemented `RSSScraper` in `src/ingestion/rss_scraper.py` and added unit tests in `tests/test_rss_scraper.py`.
- **2025-12-18**: Implemented `PDFParser` in `src/ingestion/pdf_parser.py` and added unit tests in `tests/test_pdf_parser.py`.
- **2025-12-18**: Implemented `SocialScraper` in `src/ingestion/social_scraper.py` (Reddit & Telegram). Updated `requirements.txt`.

