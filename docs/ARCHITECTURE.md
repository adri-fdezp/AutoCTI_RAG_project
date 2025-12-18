# AutoCTI RAG Architecture

## High-Level System Architecture

This diagram illustrates the two primary data flows: the **Ingestion Pipeline** (Write Path) and the **Intelligence Retrieval** (Read Path).

```mermaid
graph TD
    %% Styling
    classDef source fill:#f9f,stroke:#333,stroke-width:2px;
    classDef ingest fill:#e1f5fe,stroke:#333,stroke-width:2px;
    classDef process fill:#fff9c4,stroke:#333,stroke-width:2px;
    classDef storage fill:#e8f5e9,stroke:#333,stroke-width:2px,stroke-dasharray: 5 5;
    classDef ai fill:#f3e5f5,stroke:#6a1b9a,stroke-width:2px;
    classDef ui fill:#e0f7fa,stroke:#333,stroke-width:2px;

    %% ==========================================
    %% 1. SOURCES (External)
    %% ==========================================
    subgraph Sources [External Data Sources]
        direction TB
        Vendor_RSS(Vendor RSS / PDFs):::source
        Social_API(Twitter / Reddit / TG):::source
    end

    %% ==========================================
    %% 2. INGESTION LAYER (Collectors)
    %% ==========================================
    subgraph Ingestion_Layer [Ingestion Layer]
        direction TB
        Scraper_Gold[Gold Scraper]:::ingest
        Scraper_Signal[Signal Scraper]:::ingest
    end

    %% ==========================================
    %% 3. PROCESSING LAYER (Transformation)
    %% ==========================================
    subgraph Processing_Layer [Processing & Triage]
        direction TB
        
        %% The Filter LLM
        Triage_LLM{{Triage LLM<br/>Small Model - Llama 3}}:::ai
        
        %% Logic components
        Parser_PDF[PDF Parser / Cleaner]:::process
        Normalizer[Entity Extractor &<br/>MITRE Mapper]:::process
        Embedder[Embedding Model<br/>all-MiniLM-L6-v2]:::process
    end

    %% ==========================================
    %% 4. STORAGE LAYER (Persistence)
    %% ==========================================
    subgraph Storage_Layer [Knowledge Base]
        direction TB
        Vector_DB[(Vector DB<br/>Chroma / Qdrant)]:::storage
        Relational_DB[(Relational DB<br/>PostgreSQL)]:::storage
    end

    %% ==========================================
    %% 5. ANALYSIS & USER LAYER (Usage)
    %% ==========================================
    subgraph Analysis_Layer [RAG & API]
        direction TB
        RAG_Engine[RAG Engine]:::ai
        Risk_Profiler[Risk Profiler]:::process
        API_Gateway[FastAPI Gateway]:::ui
    end

    %% CONNECTIONS ==============================

    %% Gold Stream Flow (Trusted)
    Vendor_RSS -->|Raw PDF/HTML| Scraper_Gold
    Scraper_Gold -->|Raw Text| Parser_PDF
    Parser_PDF -->|Clean Text| Normalizer

    %% Signal Stream Flow (Untrusted)
    Social_API -->|Raw JSON| Scraper_Signal
    Scraper_Signal -->|Post Text| Triage_LLM
    Triage_LLM -->|Irrelevant| Trash(Discard):::process
    Triage_LLM -->|Relevant CTI| Normalizer

    %% Normalization & Storage
    Normalizer -->|Structured IoCs<br/>& TTPs| Relational_DB
    Normalizer -->|Text Chunks| Embedder
    Embedder -->|Vector Embeddings| Vector_DB

    %% User Interaction Flow
    User((User)) -->|Query| API_Gateway
    API_Gateway -->|Search Request| RAG_Engine
    
    %% RAG Loop
    RAG_Engine -->|Semantic Query| Vector_DB
    Vector_DB -->|Top-k Docs| RAG_Engine
    RAG_Engine -->|Enrichment| Relational_DB
    RAG_Engine -->|Context + Prompt| Inference_LLM{{Analysis LLM<br/>GPT-4 / Llama-3-70B}}:::ai
    Inference_LLM -->|Final Answer| API_Gateway
    
    %% Risk Profile Flow
    API_Gateway -->|Identity| Risk_Profiler
    Risk_Profiler -->|Fetch Exposure| Relational_DB
    Risk_Profiler -->|Risk Score| API_Gateway
```

## Data Flow Description

1.  **Ingestion (Write Path):**
    *   **Gold Stream:** High-trust data (PDFs) is parsed directly.
    *   **Signal Stream:** High-volume, low-trust data (Social Media) passes through a **Triage LLM** (Small, fast) to filter out noise/chatter before expensive processing.
    *   **Normalization:** All data is mapped to a common schema (MITRE ATT&CK) and entities (IPs, Hashes) are extracted.
    *   **Storage:**
        *   **Vector DB:** Stores the semantic meaning of the text for retrieval.
        *   **Relational DB:** Stores structured metadata (e.g., "Actor X used Malware Y on Date Z").

2.  **Retrieval (Read Path):**
    *   **User Query:** The user asks a question (e.g., "Is there a POC for CVE-2025-1234?").
    *   **Retrieval:** The system converts the question to an embedding and finds relevant chunks in the Vector DB.
    *   **Synthesis:** The **Analysis LLM** (Large, smart) receives the relevant chunks + structured context and generates a unified answer.