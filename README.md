<div align="center">
  <img src="assets/banner.svg" alt="Bridge Traffic & Pedestrian AI Data Analyst Banner" width="100%" />

  <p>
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12" />
    <img src="https://img.shields.io/badge/Streamlit-1.50%2B-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />
    <img src="https://img.shields.io/badge/Plotly-Interactive-3F4F75?style=flat-square&logo=plotly&logoColor=white" alt="Plotly" />
    <img src="https://img.shields.io/badge/Google%20Gemini-Optional%20Synthesis-4285F4?style=flat-square&logo=google&logoColor=white" alt="Google Gemini" />
    <img src="https://img.shields.io/badge/Power%20BI-41%2F41%20Measures%20Reconciled-F2C811?style=flat-square&logo=powerbi&logoColor=black" alt="Power BI Reconciled" />
    <img src="https://img.shields.io/badge/Tests-45%20Passed%20(1%20Live%20API%20Skipped)-059669?style=flat-square" alt="Tests Passing" />
    <img src="https://img.shields.io/badge/License-MIT-0F766E?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## 1. Project Overview

**Bridge Traffic & Pedestrian AI Data Analyst** is a bilingual (**Arabic-first RTL + English LTR**) traffic and pedestrian analytics application built with **Python, Streamlit, Plotly, Pandas, Pydantic, and optional Google Gemini (`google-genai`)**.

It analyzes a 6-day field traffic and pedestrian crossing survey at **El-Salab Bridge (Sandoub – El-Siniya)**, covering **96 validated survey records**, **81 observed direction-hours**, **127,769 vehicles across 8 categories**, and **24,342 independent pedestrian crossings**, reconciled **100% against all 41 Power BI DAX measures** (`Traffic.SemanticModel`) and **68,196 counter operation audit logs**.

Unlike generic LLM demos that allow language models to guess numbers from raw spreadsheets, this platform enforces a **Deterministic Computation First, LLM Synthesis Second** architecture:
- Every number, chart, and table is computed deterministically in Python against an immutable Star Schema.
- Natural-language questions are validated by **8 Pydantic-whitelisted analytical tools** before optional Gemini narrative synthesis.
- Full analytical functionality works **100% offline with zero API keys required**.

---

## 2. Problem Statement & Objectives

Field traffic surveys commonly face four analytical pitfalls:
1. **Asymmetric Observation Coverage:** Comparing raw totals across directions with unequal observation hours (`43h` vs `38h`) introduces coverage bias.
2. **Multi-Observer Overlaps:** Dividing total counts by raw survey rows (`96`) instead of true observed direction-hours (`81`) understates hourly traffic intensity.
3. **Unit Mixing:** Summing vehicles (`127,769`) and pedestrian crossings (`24,342`) into a single KPI distorts both traffic volume and pedestrian safety exposure.
4. **LLM Hallucination Risk:** Asking an LLM directly about raw Excel files risks fabricated metrics, unverified claims (e.g., crash counts or GPS coordinates not present in the dataset), and observer PII leakage.

**Objectives:**
- Reproduce all **41 Power BI semantic measures** with 100% mathematical fidelity in Python.
- Deliver a natural-language bilingual AI Data Analyst (**"اسأل بياناتك / Ask Your Data"**) that returns structured **5-part executive responses** (Direct Answer, Numeric Evidence, Defensible Insight, Actionable Recommendation, and Material Limitations) with dynamic Plotly charts and CSV downloads.
- Enforce strict privacy, prompt-injection defense, and honest evidence-boundary refusals.

---

## 3. Key Features

- **💬 Bilingual AI Data Analyst (`Ask Your Data`):** Supports natural-language Arabic & English queries, multi-turn conversational follow-ups (e.g., `"طب يوم 14؟"`, `"وماذا عن الاتجاه العكسي؟"`), 8 Pydantic-guarded tools, optional Google Gemini grounded narrative synthesis, and an offline deterministic bilingual narrator.
- **📊 Executive Dashboard & Fair 38-Hour Matched Comparison:** Synchronized global slicers (Date, Direction, Time Period, Vehicle Category, Matched-Only toggle) with KPI cards and normalized directional comparisons.
- **🚗 Traffic Volume, Peaks & 8-Class Breakdown:** Separates coverage duration from hourly intensity, distinguishes single-hour spikes (`Tukey 1.5×IQR`) from recurring daily peaks (`01:00–02:00 PM`), and preserves all 8 vehicle classes including `custom_1792135578939`.
- **🚶 Independent Pedestrian Analysis & P75 Co-Activity:** Identifies the **9 simultaneous high co-activity windows (P75)**, includes an interactive **What-If Bridge Diversion Simulator**, and provides a downloadable **2-Observer Synchronized Field Protocol CSV template**.
- **🛡️ Data Quality, Audit Logs & Power BI Reconciliation:** Interactive editable Data Dictionary, multi-observer breakdown (`15` slots / `30` rows), preserved zero-cell audit (`216` zero cells), `68,196` counter operation log reconciliation (`diff = 301` fully traced), SHA-256 manifest verification, and anonymized CSV exports.
- **🔗 Deep Linking:** Supports `?view=exec_summary&lang=en` (and `ask_data`, `traffic_analysis`, `pedestrian_bridge`, `data_qa` in `ar` or `en`).

---

## 4. Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend & App Framework** | Streamlit (`>=1.50`), Custom RTL/LTR CSS, HTML-escaped UI components |
| **Data Processing & Modeling** | Python 3.12, Pandas, NumPy, OpenPyXL, Star Schema (`src/semantic_model.py`) |
| **Visualizations** | Plotly (`plotly.graph_objects`, `plotly.express`) — 10+ bilingual interactive charts |
| **AI & Tool Validation** | Pydantic v2 (strict whitelists), Google GenAI SDK (`google-genai`, optional) |
| **Testing & QA** | Pytest, Streamlit `AppTest`, Power BI JSON Oracle Reconciliation |
| **Windows Packaging** | Native x64 WinForms C# Launcher & Installer (`packaging/`) |

---

## 5. System Architecture

```mermaid
flowchart TD
    A["Raw Survey & Power BI Reference\n(inputs/ — SHA-256 Verified)"] --> B["Data Loader & Validator\n(src/data_loader.py)"]
    B --> C["Star Schema Semantic Model\n(src/semantic_model.py)"]
    C --> D["Deterministic Metrics Engine\n(src/metrics_engine.py — 41 DAX Measures)"]
    D --> E["8 Pydantic-Guarded Tools\n(src/analysis_tools.py)"]
    E --> F["AI Orchestrator & Security Guardrail\n(src/ai_orchestrator.py)"]
    F --> G{"GEMINI_API_KEY\nConfigured?"}
    G -- "Yes" --> H["Google Gemini Grounded Narrator\n(google-genai SDK)"]
    G -- "No / Offline" --> I["Deterministic Bilingual Narrator"]
    H --> J["Bilingual Streamlit UI & Plotly Charts\n(app.py · src/charts.py · src/ui_components.py)"]
    I --> J
    D --> J
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full ER diagram and module breakdown.

---

## 6. Verified Analytical Results (100% Power BI Reconciled)

| Metric | Verified Value | Methodological Note |
|---|---|---|
| **Validated Survey Records** | `96` rows (`52` Dir 1 + `44` Dir 2) | Includes `15` multi-observer slots (`30` rows) |
| **Observed Direction-Hours (`FactCoverage`)** | `81` hours (`43` Dir 1 + `38` Dir 2) | Canonical denominator (`60` min/slot) |
| **Total Observed Vehicles** | `127,769` (`74,248` Dir 1 + `53,521` Dir 2) | Mean: `1,577.40` veh/hr (`1,726.70` vs `1,408.45`) |
| **Fair Matched Comparison (`38` Common Hours)** | `65,279` vs `53,521` (**`+11,758` / `+21.97%`**) | Identical `(date, period)` windows in both directions |
| **Single-Hour Vehicle Peak** | `4,425` veh/hr (`2026-10-14 · 12–1 PM`, Dir 1) | Statistical spike; Dir 2 peak: `2,687` (`Oct 17 · 12–1 PM`) |
| **Recurring Daily Peak Window** | `01:00–02:00 PM` (`2,141.60` Dir 1; `1,663.75` Dir 2) | Consistent across `5` days (Dir 1) and `4` days (Dir 2) |
| **Dominant & Heavy Vehicle Shares** | Private Cars `49.75%` (`63,559`) · Heavy Trucks `5.85%` (`7,478`) | Heavy truck share higher in Dir 2 (`6.88%` vs `5.11%`) |
| **Independent Pedestrian Crossings** | `24,342` (`17,478` Dir 1 + `6,864` Dir 2) | Never summed with vehicles (`406.47` vs `180.63`/hr) |
| **High Co-Activity Priority Windows (P75)** | `9` windows (`4` Dir 1 + `5` Dir 2) | Direction-specific P75 thresholds |
| **Counter Operation Audit Logs** | `68,196` events (`sum(delta) = 151,810`) | `301`-unit diff fully traced (`300` in `B-33` + `1` in `A-24`) |

---

## 7. Application Screenshots

> Captured directly from the running Streamlit application.

### 💬 Ask Your Data — Bilingual AI Analyst (Arabic RTL)
![Ask Your Data Arabic View](screenshots/01_ask_your_data_ar.png)

### 📊 Executive Summary & Matched 38-Hour Comparison (English LTR)
![Executive Summary English View](screenshots/02_executive_summary_en.png)

### 🚶 Pedestrian Analysis & P75 Co-Activity Windows (Arabic RTL)
![Pedestrians and Co-Activity View](screenshots/03_pedestrians_coactivity_ar.png)

### 🛡️ Data Quality, Audit Logs & Power BI Reconciliation (English LTR)
![Data Quality and QA View](screenshots/04_data_quality_qa_en.png)

---

## 8. Project Structure

```text
bridge-traffic-ai-analyst/
├── app.py                              # Main 5-view bilingual Streamlit application
├── requirements.txt                    # Python dependencies
├── pytest.ini                          # Pytest configuration
├── input_manifest.json                 # SHA-256 integrity manifest for survey inputs
├── run_windows.bat                     # Windows quick-launch helper
├── .env.example                        # Safe environment variable template
├── .streamlit/
│   └── config.toml                     # Teal/Slate theme + XSRF/CORS security config
├── src/
│   ├── config.py                       # Constants, palette, Gemini chain, local key storage
│   ├── data_loader.py                  # Read-only loader, SHA-256 verifier, audit log decoder
│   ├── semantic_model.py               # Immutable Star Schema (8 tables)
│   ├── metrics_engine.py               # 41 Power BI-reconciled measures + 12 QA checks
│   ├── analysis_tools.py               # 8 Pydantic-guarded analytical tools + NL router
│   ├── ai_orchestrator.py              # Security guardrail + Gemini / deterministic narrator
│   ├── charts.py                       # 10+ bilingual Plotly chart builders
│   └── ui_components.py                # RTL/LTR CSS, HTML-escaped KPI cards, safe Markdown renderer
├── tests/
│   ├── test_baseline_qa.py             # SHA-256, Star Schema, 12 QA checks, 41 Power BI oracles
│   ├── test_tools_and_charts.py        # Pydantic whitelists, injection defense, 10 Plotly charts
│   ├── test_ai_analyst_queries.py      # 27 NL queries, follow-up memory, prompt-injection tests
│   └── test_security_and_ui.py         # Secret hygiene, XSRF/CORS, local key store, AppTest UI
├── packaging/                          # Zero-dependency Windows C# launcher & installer scripts
├── docs/                               # Architecture, Data Dictionary, Interview Prep, GitHub/LinkedIn
├── reports/                            # Audit, Implementation, Testing, Security, Performance, Delivery
├── assets/                             # Vector header banner
├── screenshots/                        # Real screenshots from the running app
└── inputs/                             # (Gitignored) Confidential field survey & Power BI files
```

---

## 9. Installation & Setup

### Prerequisites
- Python **3.11+** (tested on **Python 3.12.10**)
- Place the validated field survey files listed in `input_manifest.json` inside `inputs/` (excluded from Git for client confidentiality).

### Setup & Run (Windows PowerShell)
```powershell
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. (Optional) Configure Gemini API key for live narrative synthesis
# The app works 100% offline with verified deterministic narratives if omitted.
$env:GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"

# 4. Launch the Streamlit application
streamlit run app.py
```

---

## 10. Testing & Verification

Run the complete test suite:
```powershell
pytest
```

Latest verified run:
- **`45 passed, 1 skipped, 0 failed`** in **`15.90s`** (`test_live_gemini_integration_if_key_present` skips cleanly when `GEMINI_API_KEY` is unset).
- See [reports/TESTING_REPORT.md](reports/TESTING_REPORT.md), [reports/SECURITY_REVIEW.md](reports/SECURITY_REVIEW.md), and [reports/PERFORMANCE_REPORT.md](reports/PERFORMANCE_REPORT.md) for detailed evidence.

---

## 11. Limitations & Future Improvements

### Documented Data Limitations
- **Partial Temporal Coverage:** `81` of `120` possible daytime direction-hours were observed (`39` unobserved slots, including Dir 2 on `2026-10-12`); no overnight observations (`17:00–07:00`).
- **Unseparated Pedestrian Path:** Pedestrian counts record total crossings (`24,342`) without separating bridge-deck vs at-grade surface crossings.
- **No Spatial/Crash/Speed Telemetry:** The dataset contains no GPS coordinates, vehicle speeds, queue lengths, or crash records.
- **Unnamed Class:** `30` vehicles (`0.0235%`) appear under `custom_1792135578939` on `2026-10-16` (Dir 2).

### Planned Improvements
- Deploy the **2-Observer Synchronized Field Protocol** (downloadable CSV template included in View 4) to measure true **Bridge Capture Rate %**.
- Add multi-campaign Excel upload with automated schema validation.
- Add GitHub Actions CI workflow for automated `pytest` execution on pull requests.

---

## 12. Author

**Ahmed Mohamed Refaat**
- GitHub: [https://github.com/ahmedmohamedrefaat1](https://github.com/ahmedmohamedrefaat1)
- LinkedIn: [https://www.linkedin.com/in/ahmedmohamedrefaat1/](https://www.linkedin.com/in/ahmedmohamedrefaat1/)

Licensed under the [MIT License](LICENSE).
