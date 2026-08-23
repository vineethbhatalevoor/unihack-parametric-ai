# ⚡ Parametric AI — Autonomous Industrial Product Intelligence Engine

[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-19.0-61DAFB?style=flat&logo=react&logoColor=black)](https://react.dev)
[![Vite](https://img.shields.io/badge/Vite-8.0-646CFF?style=flat&logo=vite&logoColor=white)](https://vitejs.dev)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-1.5%20%2F%202.0%20Flash-4285F4?style=flat&logo=google&logoColor=white)](https://ai.google.dev)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)

> **Autonomous industrial product data enrichment, visual spatial provenance, truth reconciliation, and zero-truncation dataset reasoning engine for modern industrial commerce.**

---

## 📌 Overview

Industrial product catalogs are plagued by fragmented attributes, missing technical specifications, inconsistent units of measure (UOM), and conflicting distributor feeds. **Parametric AI** provides an autonomous full-stack pipeline that extracts, normalizes, arbitrates, and formats industrial technical data directly into enterprise distribution standards.

Whether auditing a single technical part with visual bounding-box provenance or batch-processing catalogs across **1,000+ SKUs**, Parametric AI guarantees **100% schema alignment with zero data truncation** and outputs the exact **252-Column Unilog Master Delivery Schema**.

---

## 🚀 Key Modules & Capabilities

### 1. 🔬 SpecLens™ Visual Spatial Provenance
* **Ground-Truth Bounding Boxes**: Maps extracted attributes directly to their physical $(x_0, y_0, x_1, y_1)$ coordinate bounding boxes on original manufacturer PDF datasheets.
* **Auditability**: Eliminates hallucinations by anchoring every numeric specification to verified document lines.

### 2. 📊 50-Slot Attribute Triplet Mapping & Unit Normalization
* **Dynamic Triplet Extraction**: Formats technical specifications into structured `ATTRIBUTE_LABEL`, `ATTRIBUTE_VALUE`, and `ATTRIBUTE_UOM` triplets across 50 dedicated slots (150 columns).
* **Pint Dimensional Harmonization**: Converts fractional and imperial measurements into standardized SI/metric units (e.g., `50-1/4 in` $\rightarrow$ `1276.35 mm`, `16 ft` $\rightarrow$ `4.88 m`, `45 lbs` $\rightarrow$ `20.41 kg`, `V`, `A`, `RPM`, `dBA`).

### 3. ⚖️ Multi-Source Truth Reconciliation & Conflict Arbitration
* **Source Authority Hierarchy**: Ranks data sources based on domain reliability:
  $$\text{Manufacturer PDF Datasheet (0.98)} > \text{Official OEM Web (0.92)} > \text{Distributor Feed (0.60)} > \text{E-Commerce Portal (0.40)}$$
* **Conflict Audit Trail**: Detects conflicting specifications across multiple distributor feeds and arbitrates discrepancies using domain-level authority weighting.

### 4. 🕸️ Interactive Knowledge Graph Matrix
* **Relational Ontology**: Dynamically renders category nodes, electrical tolerances, compliance standards, and attribute relationships across industrial taxonomy paths.

### 5. ⚡ Evaluator Batch Processor (252-Column Master Delivery Engine)
* **Exact 252-Column Alignment**: Matches the sequence and formatting constraints of standard distribution deliverables.
* **Strict Constraints Enforcement**:
  * `INVOICE_DESC`: Hard-enforced $\le 40$ characters, 100% UPPERCASE.
  * `MOBILE_DESC`: Hard-enforced $60–80$ characters, sentence case.
* **Asset & OEM Discovery**: Resolves official manufacturer URLs, reference endpoints, specification sheets, and standardized image assets (`{BRAND}_{MPN}.jpg`).

### 6. 🤖 Instant Dataset Intelligence QA Chatbot
* **Zero-Cost Instant Reasoning**: Ingests and queries active SKUs or full 1,000+ SKU catalogs in under 300ms without requiring external API dependencies.
* **Dual-Scope Routing**:
  * **Active SKU Scope**: Answers specific queries on electrical ratings, conflict logs, regulatory certifications, and single attributes.
  * **Entire Catalog Scope**: Computes brand distributions, total unique manufacturers, category breakdowns, and catalog-wide conflict audits.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph Ingestion ["📥 1. Multi-Modal Data Ingestion"]
        A[Evaluator CSV / Excel Catalog<br/>1,000+ SKUs & Unseen Datasets]
        PDF[Manufacturer Technical PDFs<br/>Engineering Datasheets & Blueprints]
    end

    subgraph Processing ["⚙️ 2. Core Processing & Normalization Engine"]
        A --> B[Autonomous OEM Discovery<br/>DuckDuckGo & Domain Resolver]
        B --> C[Gemini Flash LLM & Fast Parser]
        C --> D[50-Slot Attribute Triplet Extractor<br/>Label, Value, UOM Triplet Array]
        D --> E[Pint Unit Normalizer<br/>Fractional & SI / Metric Harmonization]
        
        PDF --> F[SpecLens™ Spatial Engine<br/>Bounding Box Coordinate Extraction x0, y0, x1, y1]
        
        E --> G[Truth Reconciler & Conflict Engine<br/>Authority Hierarchy: Datasheet 0.98 > Web 0.92 > Feed 0.60]
        F --> G
        
        A --> H[Inverted Token & Identifier Indexer<br/>Zero-Truncation Row & Column Map]
    end

    subgraph Knowledge ["🕸️ 3. Relational Knowledge Graph"]
        G --> KG[Knowledge Graph Matrix<br/>Category Taxonomy, Standards & Component Links]
    end

    subgraph Intelligence ["🧠 4. Intelligence, UI & Production Delivery"]
        G --> M[252-Column Unilog Master Deliverable<br/>Enforced Invoice <=40 & Mobile <=80 Rules]
        H --> L[Dataset Intelligence QA Chatbot<br/>Dual-Scope: Active SKU & Entire Catalog QA]
        F --> UI[Interactive Park UI Dashboard<br/>SpecLens Viewer & Attribute Override Audit]
        KG --> UI
        L --> UI
        M --> UI
    end
```

---

## 💻 Tech Stack

- **Backend & Data Processing**: Python 3.10+, FastAPI, Uvicorn, Pandas, OpenPyXL, Pint (Unit Normalization Engine), PyPDF (Spatial Coordinate Extraction), Pydantic, Requests, BeautifulSoup4, DuckDuckGo Search API
- **AI, Reasoning & Indexing**: Google Gemini Flash (`gemini-2.0-flash` / `gemini-1.5-flash`), Zero-Cost Fast Inverted Token Indexer, Authority-Weighted Truth Reconciliation Engine
- **Frontend & Visualization**: React 19, Vite 8, Lucide React, Canvas Confetti, Park UI Dark-Mode Design System (CSS Custom Properties & Micro-animations), Client-Side Stream Parser
- **Testing & Quality Assurance**: FastAPI TestClient, Starlette, Pytest, Automated Dataset Parity & 252-Column Validation Suites (`test_large_dataset_qa.py`, `test_large_columns_dataset_qa.py`, `dry_run_test.py`)

---
## 📂 Project Structure

```bash
parametric-ai/
├── backend/
│   ├── dataset_indexer.py            # Scalable inverted index & search engine (1,000+ rows/cols)
│   ├── dataset.py                    # In-memory baseline industrial product catalog
│   ├── extractor.py                  # Gemini Flash 50-slot structured attribute extraction
│   ├── gemini_engine.py              # Query-first dataset reasoning & LLM chat engine
│   ├── knowledge_graph.py            # Relational ontology & product taxonomy graph
│   ├── main.py                       # FastAPI REST API service & endpoints
│   ├── pdf_parser.py                 # Spatial PDF coordinate & bounding-box extractor
│   ├── pipeline.py                   # Autonomous batch catalog enrichment pipeline
│   ├── search_scraper.py             # DuckDuckGo search & OEM domain discovery scraper
│   ├── truth_reconciler.py           # Multi-source authority-weighted conflict arbiter
│   └── unit_normalizer.py            # Pint dimensional & SI / Metric normalization engine
├── src/
│   ├── assets/                       # Static media, icons & vector assets
│   ├── components/
│   │   └── BatchProcessor.jsx        # 5-stage evaluator batch processor & 252-column generator
│   ├── App.css                       # Application layout & UI styles
│   ├── App.jsx                       # Main orchestrator (SpecLens, Chatbot QA, Reconciler)
│   ├── index.css                     # Park UI dark-mode design system & micro-animations
│   └── main.jsx                      # React 19 root mounting entrypoint
├── dry_run_test.py                   # Full catalog pipeline dry-run validator
├── index.html                        # Single Page Application HTML entrypoint
├── package.json                      # Node.js dependencies & scripts (Vite + React 19)
├── requirements.txt                  # Python dependencies (FastAPI, Pandas, OpenPyXL, Pint)
├── test_chat_dataset.py              # Backend dataset chat & query retrieval tests
├── test_large_columns_dataset_qa.py  # QA test suite for 1,000+ column ultra-wide datasets
├── test_large_dataset_qa.py          # QA test suite for 2,500+ row dataset ingestion
├── test_sample.csv                   # Sample validation dataset
└── vite.config.js                    # Vite bundler & development server configuration
```

---

## ⚡ Getting Started

### Prerequisites
- **Python 3.10+** installed
- **Node.js 18+** & `npm` installed
- *(Optional)* Google Gemini API Key (a deterministic zero-cost index engine runs natively without an API key)

---

### 1. Clone Repository & Install Dependencies

```bash
# Clone the repository
git clone https://github.com/vineethbhatalevoor/unihack_parametric-ai.git
cd parametric-ai

# Install Python backend dependencies
pip install -r requirements.txt

# Install Frontend dependencies
npm install
```

### 2. Configure Environment (Optional)

```bash
# Create a .env file in the root directory (or set environment variables):
# Linux / macOS
export GEMINI_API_KEY="your-gemini-api-key-here"

# Windows (PowerShell)
$env:GEMINI_API_KEY="your-gemini-api-key-here"

# Note: Parametric AI features a built-in offline parametric reasoning engine that works 100% locally with zero API cost. An external Gemini API key is only required for live dynamic web synthesis.
```


### 3. Run the Development Servers

**Start the Python Backend (FastAPI):**
```bash
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```
Backend API will be running at http://localhost:8000 (Interactive Docs: http://localhost:8000/docs)

**Start Frontend (Vite + React):**
```bash
npm run dev
```
Frontend UI will be running at http://localhost:5173

Deployment Phase
*****yet to deploye



---

## 🧪 Testing & Validation Suites

Parametric AI includes automated verification suites covering large-scale ingestion, zero-truncation assertions, and query-first retrieval:

```bash
# 1. Test 1,000+ Row Dataset Ingestion & QA (2,500 data rows)
python test_large_dataset_qa.py

# 2. Test 1,000+ Column Wide Dataset Ingestion & QA (1,050 columns)
python test_large_columns_dataset_qa.py

# 3. Test Dataset Chat & Query-First Retrieval
python test_chat_dataset.py

# 4. Dry Run Full Catalog Pipeline
python dry_run_test.py
```

---

## 📡 Key API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Service health and active product counts |
| `GET` | `/api/products` | Retrieve all active catalog products |
| `POST` | `/api/analyze` | Perform unit normalization, truth reconciliation & SpecLens extraction |
| `POST` | `/api/upload_dataset` | Ingest arbitrary CSV/Excel datasets without row or column limits |
| `POST` | `/api/chat_dataset` | Dataset-wide query-first QA across all indexed rows and columns |
| `POST` | `/api/process_evaluator_dataset` | Evaluator batch pipeline generating 252-column Unilog Excel deliverable |
| `POST` | `/api/update_attribute` | Human-in-the-loop attribute modification and audit update |

---

