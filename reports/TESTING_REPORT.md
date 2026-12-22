# Testing & Verification Report

**Project:** Bridge Traffic & Pedestrian AI Data Analyst  
**Environment:** Windows 11/10 · Python 3.12.10 (`.venv`) · Streamlit 1.69.0 · Pandas 2.3.3 · Plotly 6.9.0 · Pydantic 2.14.4 · Pytest 9.2.0  
**Execution Date:** 2026-12-23

---

## 1. Automated Test Suite Summary

Command executed:
```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
```

| Test Module | Total | Passed | Skipped | Failed | Coverage Focus |
|---|---:|---:|---:|---:|---|
| `tests/test_baseline_qa.py` | 8 | 8 | 0 | 0 | SHA-256 manifest integrity, Star Schema row counts, 12 QA checks, exact headline metrics, P75 co-activity, 68,196 audit logs, 41 Power BI JSON oracle measures |
| `tests/test_tools_and_charts.py` | 4 | 4 | 0 | 0 | Pydantic whitelist enforcement, SQL/code injection rejection, all 8 guarded analytical tools, all 10 Plotly chart builders (AR & EN) |
| `tests/test_ai_analyst_queries.py` | 30 | 29 | 1 | 0 | 27 bilingual exploratory NL queries (including What-If, false premises, unit-mixing refusals, out-of-range dates), multi-turn conversational follow-up memory, prompt-injection/PII guardrails |
| `tests/test_security_and_ui.py` | 4 | 4 | 0 | 0 | Secret & developer-path hygiene scan, XSRF/CORS config enforcement, local Gemini key storage lifecycle, Streamlit `AppTest` rendering across all 5 views (AR & EN) |
| **Total** | **46** | **45** | **1** | **0** | **100% of executable tests passed (15.90s total runtime)** |

---

## 2. Documented Test Limitations (Skipped Test)

- **`tests/test_ai_analyst_queries.py::test_live_gemini_integration_if_key_present` — SKIPPED**
  - **Reason:** `GEMINI_API_KEY` is intentionally not configured in the local test environment or repository (security rule: never commit or assume live credentials).
  - **Verification Status:** The Gemini integration code path (`_call_gemini_grounded_narrator`), JSON payload construction, model fallback chain (`gemini-2.5-flash` → `gemini-2.5-flash-lite` → `gemini-2.0-flash`), and graceful offline fallback are implemented and verified; live API synthesis requires the user to supply a valid `GEMINI_API_KEY` at runtime.

---

## 3. Additional Functional & UI Verifications

- **Streamlit Live Server & Headless Browser Rendering:** Verified `streamlit run app.py` starts cleanly on `127.0.0.1`, responds `200 OK` on `/_stcore/health`, and renders Arabic RTL and English LTR views without runtime exceptions or `use_container_width` deprecation warnings.
- **Power BI Oracle Reconciliation:** Verified 100% numerical agreement across all `41` DAX measures (`calculation_validation.json`) and table row counts (`baseline/validation.json`).
