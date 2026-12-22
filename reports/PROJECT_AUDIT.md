# Project Technical Audit Report

**Project:** Bridge Traffic & Pedestrian AI Data Analyst (`bridge-traffic-ai-analyst`)  
**Owner:** Ahmed Mohamed Refaat  
**Audit Date:** 2026-12-23  
**Scope:** Full source code (`app.py`, `src/`), packaging pipeline (`packaging/`), test suite (`tests/`), configuration files, and reference dataset metadata (`input_manifest.json`, `inputs/`).

---

## 1. Project Inventory (Verified)

| Category | Components | Status |
|---|---|---|
| **Core Application** | `app.py` (5-view bilingual Streamlit app) | Functional; improved bilingual parity, query-param deep linking, and caching |
| **Data & Semantic Layer** | `src/config.py`, `src/data_loader.py`, `src/semantic_model.py`, `src/metrics_engine.py` | 100% reconciled with Power BI (`Traffic.SemanticModel`, 41 DAX measures) |
| **AI & Guarded Tools** | `src/analysis_tools.py`, `src/ai_orchestrator.py` | 8 Pydantic-validated tools, conversational follow-up memory, prompt-injection guardrail |
| **Visualization & UI** | `src/charts.py`, `src/ui_components.py` | 10+ Plotly charts (AR/EN), RTL/LTR CSS, HTML-escaped KPI cards, safe Markdown cards |
| **Desktop Packaging** | `packaging/` (`BridgeTrafficLauncher.cs`, `BridgeTrafficInstaller.cs`, `build_client_package.py`, `verify_clean_windows.py`) | Hardened (removed literal key fragments and hardcoded machine paths) |
| **Automated Tests** | `tests/` (4 test modules, 46 test cases) | 45 passed, 1 skipped (live Gemini API requires `GEMINI_API_KEY`) |
| **Reference Inputs** | `inputs/` (5 files, SHA-256 verified, gitignored) | Untouched; 100% SHA-256 manifest match |

---

## 2. Audit Findings & Severity Classification

| ID | Area | Severity | Finding (Pre-Fix) | Resolution |
|---|---|---|---|---|
| **AUD-01** | Security | **High** | Partial API key strings (`AQ.Ab8RN6`, `Ab8RN6Jwmo`) hardcoded inside `packaging/build_client_package.py` and `packaging/verify_clean_windows.py`. | **Fixed:** Replaced with regex-based secret scanners (`AIza...`, `AQ....`, `sk-...`) containing zero literal key fragments. |
| **AUD-02** | Security | **High** | `packaging/templates/streamlit_config.toml` disabled `enableXsrfProtection = false` and `enableCORS = false`, and no root `.streamlit/config.toml` existed. | **Fixed:** Restored `enableXsrfProtection = true` and `enableCORS = true`, and added root `.streamlit/config.toml`. |
| **AUD-03** | Security / UI | **High** | `src/ui_components.py` injected AI-generated response text into raw `<div>` blocks with `unsafe_allow_html=True`, creating an XSS vector and breaking Markdown (`**bold**`, `` `code` ``) rendering. | **Fixed:** HTML-escaped all KPI/header labels and moved AI response bodies to safe native `st.markdown()` inside bordered containers. |
| **AUD-04** | Portability | **Medium** | Hardcoded developer paths (`E:\BridgeTrafficAI_BuildTemp`, `E:\Anaconda`, `C:\Users\NOUR SOFT\...`) in packaging scripts and legacy reports. | **Fixed:** Replaced with `tempfile.gettempdir()`, `sys.executable`, and environment variable overrides (`BRIDGE_BUILD_TEMP`, `BRIDGE_DELIVERY_DIR`). |
| **AUD-05** | Documentation | **High** | `README.md` was empty (`.`, 2 bytes); internal prompt handoff files (`MESSAGE_TO_ANTIGRAVITY.txt`, `AGENT_TASK.md`, `START_HERE_AR.md`) cluttered the repository root. | **Fixed:** Removed internal handoff clutter, organized `/docs`, `/reports`, `/assets`, `/screenshots`, and wrote a complete publication-ready `README.md`. |
| **AUD-06** | UX / i18n | **Medium** | Switching to English mode left Views 2–5 KPI cards and tabs in Arabic; `STUDY_LOCATION_EN` had inconsistent naming (`El-henawy / El-Salab`). | **Fixed:** Standardized `STUDY_LOCATION_EN`, translated Views 2–5 KPI cards and tabs, and added `?view=...&lang=...` deep linking. |
| **AUD-07** | Compatibility | **Medium** | 42 occurrences of deprecated `use_container_width=True` triggered Streamlit 1.69 deprecation warnings; `GEMINI_MODEL_CHAIN` listed non-standard model names. | **Fixed:** Migrated all 42 calls to `width="stretch"`, updated `requirements.txt` to `streamlit>=1.50.0,<2.0.0`, and updated `GEMINI_MODEL_CHAIN` to stable Gemini Flash models (`gemini-2.5-flash`, `gemini-2.5-flash-lite`, `gemini-2.0-flash`). |
| **AUD-08** | Performance | **Low** | `app.py` computed unused `full_kpis` on every rerun and re-executed the default welcome NL query on every sidebar interaction before chat input. | **Fixed:** Removed unused `full_kpis` and cached the welcome response per `(active_scope, lang_choice)`. |

---

## 3. Domain & Analytical Integrity Verification

All core analytical rules were verified programmatically against `inputs/Traffic_Survey_Combined.xlsx` and `inputs/Traffic_Arabic_PowerBI_Enhanced.zip`:
- **Zero Data Leakage / Zero Unit Mixing:** Vehicles (`127,769`) and pedestrian crossings (`24,342`) remain strictly separated.
- **Exact Coverage Denominators:** `81` observed direction-hours (`43` Dir 1 + `38` Dir 2) derived from `96` raw rows (`15` multi-observer slots = `30` rows).
- **Matched Fair Comparison:** `38` common hours yield `65,279` vs `53,521` vehicles (`+11,758` / `+21.97%`).
- **Power BI Oracle Match:** 100% match across all `41` DAX measures in `calculation_validation.json`.
