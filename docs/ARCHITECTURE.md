# System Architecture — Bridge Traffic & Pedestrian AI Data Analyst

## 1. High-Level Architecture Overview

**Bridge Traffic & Pedestrian AI Data Analyst** is a bilingual (Arabic-first RTL + English LTR) analytical web application built with **Streamlit**, **Plotly**, **Pandas**, **Pydantic**, and optional **Google Gemini (`google-genai`)** grounded narrative synthesis.

The core architectural principle is **Deterministic Computation First, LLM Synthesis Second**:
- Every KPI, aggregation, matched-window comparison, percentile threshold, and chart is computed deterministically in Python against a **Star Schema** reconciled 100% with the reference Power BI semantic model (`Traffic.SemanticModel`).
- Natural-language questions are validated against strict **Pydantic whitelists** and routed to **8 guarded analytical tools** (`src/analysis_tools.py`).
- When a `GEMINI_API_KEY` is configured, Google Gemini receives only the **anonymized, pre-computed Python results** to synthesize a 5-part executive narrative. When no API key is present (or on network/API errors), the system transparently uses its verified deterministic bilingual narrator with zero degradation in numerical accuracy.

```mermaid
flowchart TD
    A["Raw Field Survey & Power BI Reference\n(inputs/ — SHA-256 Verified Read-Only)"] --> B["Data Loader & Integrity Validator\n(src/data_loader.py)"]
    B --> C["Star Schema Semantic Model\n(src/semantic_model.py)\nDimDate · DimDirection · DimPeriod · DimVehicleCategory\nFactVehicleCount · FactPedestrianCount · FactCoverage"]
    C --> D["Deterministic Metrics Engine\n(src/metrics_engine.py)\n41 Power BI DAX-Reconciled Measures + 12 QA Checks"]
    D --> E["8 Guarded Pydantic Analytical Tools\n(src/analysis_tools.py)"]
    E --> F["AI Orchestrator & Security Guardrail\n(src/ai_orchestrator.py)"]
    F --> G{"GEMINI_API_KEY\nConfigured?"}
    G -- "Yes" --> H["Google Gemini Grounded Narrator\n(google-genai SDK — JSON 5-Part Output)"]
    G -- "No / Fallback" --> I["Deterministic Bilingual Narrator\n(Arabic RTL + English LTR)"]
    H --> J["Streamlit UI & Dynamic Plotly Charts\n(app.py · src/charts.py · src/ui_components.py)"]
    I --> J
    D --> J
```

---

## 2. Module Responsibilities

| Module | Primary Responsibility |
|---|---|
| `app.py` | Streamlit multi-view application with synchronized global slicers (Date, Direction, Period, Vehicle Category, Matched-Only toggle), 5 analytical views, interactive What-If simulator, and CSV exports. |
| `src/config.py` | Study metadata, direction/category mappings, Power BI color palette, Gemini model fallback chain, and local per-user API key management (`%LOCALAPPDATA%\BridgeTrafficAI`). |
| `src/data_loader.py` | Read-only Excel/ZIP loader, SHA-256 manifest verifier (`input_manifest.json`), row-level arithmetic validation, observer anonymization (`راصد #01`..`راصد #15`), and decoder for the 68,196 counter operation audit logs. |
| `src/semantic_model.py` | Builds the immutable `SemanticModel` Star Schema (`DimDate`, `DimDirection`, `DimPeriod`, `DimVehicleCategory`, `FactVehicleCount`, `FactPedestrianCount`, `FactCoverage`, `FactPeriodSummary`). |
| `src/metrics_engine.py` | Pure-Python implementation of all 41 Power BI measures, matched 38-hour fair comparisons, Tukey `1.5×IQR` outlier detection, P75 co-activity thresholds, and the 12-check automated QA suite. |
| `src/analysis_tools.py` | 8 Pydantic-validated analytical tools (`ScopeInputModel`, `AggregationQueryInput`, `DirectionComparisonInput`, `PeaksAndAnomaliesInput`, `PedestrianCoactivityInput`, `CoverageAndQualityInput`, `WhatIfScenarioInput`, `EvidenceBoundaryInput`), bilingual NL router, and conversational follow-up memory. |
| `src/ai_orchestrator.py` | Prompt-injection & PII security guardrail, tool execution orchestration, optional Gemini grounded JSON synthesis, and deterministic bilingual fallback narrator. |
| `src/charts.py` | 10+ interactive Plotly chart builders (bar, grouped comparison, daily trend, period profile, heatmaps, stacked composition, P75 co-activity scatter) in Arabic RTL and English LTR. |
| `src/ui_components.py` | Custom RTL/LTR CSS, HTML-escaped KPI cards, and safe Markdown rendering for the 5-part AI Analyst response. |
| `packaging/` | Zero-dependency Windows desktop packaging pipeline (`BridgeTrafficLauncher.cs`, `BridgeTrafficInstaller.cs`, `build_client_package.py`, `verify_clean_windows.py`). |

---

## 3. Star Schema Data Model

```mermaid
erDiagram
    DimDate ||--o{ FactVehicleCount : "التاريخ (6 days)"
    DimDate ||--o{ FactPedestrianCount : "التاريخ"
    DimDate ||--o{ FactCoverage : "التاريخ"
    DimDirection ||--o{ FactVehicleCount : "مفتاح الاتجاه (2 dirs)"
    DimDirection ||--o{ FactPedestrianCount : "مفتاح الاتجاه"
    DimDirection ||--o{ FactCoverage : "مفتاح الاتجاه"
    DimPeriod ||--o{ FactVehicleCount : "ترتيب الفترة (10 slots)"
    DimPeriod ||--o{ FactPedestrianCount : "ترتيب الفترة"
    DimPeriod ||--o{ FactCoverage : "ترتيب الفترة"
    DimVehicleCategory ||--o{ FactVehicleCount : "ترتيب الفئة (8 classes)"
```

### Key Analytical Invariants Enforced by Architecture
1. **Strict Unit Separation:** Vehicle counts (`FactVehicleCount`, total `127,769`) and pedestrian crossings (`FactPedestrianCount`, total `24,342`) are stored in separate fact tables and are never summed into a combined traffic KPI.
2. **Coverage-Normalized Denominators:** Hourly means always divide by observed direction-hours (`FactCoverage`: `81` total = `43` Dir 1 + `38` Dir 2), never by raw survey rows (`96`, which includes `15` multi-observer slots = `30` rows).
3. **Matched-Window Fairness:** Direct volume comparisons between directions isolate the `38` common `(date, period)` windows observed simultaneously in both directions (`65,279` vs `53,521` vehicles, `+21.97%`).
4. **Zero & Unnamed-Class Preservation:** All `216` zero cells across the 9 count columns and all `30` vehicles in `custom_1792135578939` are preserved rather than imputed or dropped.
5. **Audit Log Isolation:** The `68,196` counter operation logs (`AuditOperationLogs`) are decoded strictly for reconciliation (`net_delta = 151,810` vs `152,111`, `diff = 301`) and are never added to street counts.
