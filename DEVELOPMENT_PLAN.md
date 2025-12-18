# Development Plan: AutoCTI RAG

## Phase 1: Foundation & Ingestion (Weeks 1-2)
- [ ] **Project Setup**: Initialize Git, Poetry/Pipenv, Docker.
- [ ] **Gold Stream Ingestion**:
    - [ ] Create `rss_scraper.py` to fetch from vendors (Cisco, MS).
    - [ ] Implement PDF parsing (e.g., `pypdf`, `unstructured`).
- [ ] **Signal Stream Ingestion**:
    - [ ] Create `social_scraper.py` using PRAW (Reddit) and Telethon (Telegram).
    - [ ] Implement rate limiting and ethical constraints (robots.txt).

## Phase 2: Processing & Storage (Weeks 3-4)
- [ ] **Triage Layer**:
    - [ ] Integrate a small LLM (e.g., via Ollama or HuggingFace) for binary classification (Relevant/Noise).
    - [ ] Create prompt templates for triage.
- [ ] **Normalization**:
    - [ ] Implement entity extraction (IoCs: IPs, hashes, CVEs).
    - [ ] Map findings to MITRE ATT&CK framework automatically.
- [ ] **Storage Setup**:
    - [ ] Spin up ChromaDB or Qdrant (Docker).
    - [ ] Spin up PostgreSQL for metadata.
    - [ ] Implement `VectorStore` interface.

## Phase 3: RAG & Analysis (Weeks 5-6)
- [ ] **RAG Engine**:
    - [ ] Implement semantic search.
    - [ ] Build the context window for the LLM.
    - [ ] Implement citation tracking (source attribution).
- [ ] **Risk Profiler**:
    - [ ] Implement `DigitalFootprint` collector (mock/simulated for thesis safety).
    - [ ] Create `ExposureAnalysis` logic.

## Phase 4: API & Dashboard (Week 7)
- [ ] **Backend API**:
    - [ ] Build FastAPI endpoints for search and risk profiling.
- [ ] **Frontend**:
    - [ ] Simple Streamlit or React dashboard to visualize the Knowledge Graph and chat interface.

## Phase 5: Testing & Validation (Week 8)
- [ ] **Unit Tests**: Coverage for scrapers and parsers.
- [ ] **Integration Tests**: End-to-end flow validation.
- [ ] **Evaluation**: Measure latency reduction and noise filtering accuracy against a labeled dataset.
