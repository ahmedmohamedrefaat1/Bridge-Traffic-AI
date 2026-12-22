# Security & Reliability Review

**Project:** Bridge Traffic & Pedestrian AI Data Analyst  
**Owner:** Ahmed Mohamed Refaat  
**Review Date:** 2026-12-23

---

## 1. Security Controls Audited & Verified

| Control Area | Status | Evidence / Implementation |
|---|---|---|
| **Secrets & Credentials Hygiene** | **PASS** | Zero hardcoded API keys, tokens, or key fragments across all tracked files (`tests/test_security_and_ui.py::test_no_hardcoded_secrets_or_developer_paths_in_source`). `.env` and `.streamlit/secrets.toml` are gitignored; `.env.example` contains placeholder only. |
| **Input Validation & Injection Defense** | **PASS** | All 8 analytical tools enforce strict Pydantic v2 whitelists (`VALID_GROUP_DIMENSIONS`, `VALID_METRICS`, `STUDY_DATES_ISO`) and block code/SQL injection patterns (`__import__`, `eval`, `exec`, `DROP TABLE`, etc.). |
| **Prompt Injection & PII Guardrail** | **PASS** | `PROMPT_INJECTION_PATTERNS` in `src/ai_orchestrator.py` intercepts attempts to override system instructions, extract `GEMINI_API_KEY`, or reveal raw observer names (`اسم الراصد`). |
| **Observer Privacy / PII Isolation** | **PASS** | Raw observer names are anonymized on load (`راصد #01`..`راصد #15`), excluded from Gemini JSON payloads, and dropped prior to CSV downloads in `app.py`. |
| **XSS / HTML Injection Mitigation** | **PASS** | `src/ui_components.py` HTML-escapes all KPI card and header values via `html.escape()` and renders AI-generated prose using native `st.markdown()` without `unsafe_allow_html=True`. |
| **Web Security (XSRF & CORS)** | **PASS** | Both `.streamlit/config.toml` and `packaging/templates/streamlit_config.toml` enforce `enableXsrfProtection = true` and `enableCORS = true`, with `showErrorDetails = false` in root config. |
| **Client Data Confidentiality** | **PASS** | `inputs/` is excluded from Git via `.gitignore` and verified read-only via SHA-256 checksums (`input_manifest.json`). |

---

## 2. Vulnerabilities Found & Remediated During Review

1. **Removed literal API key prefix fragments** (`AQ.Ab8RN6`, `Ab8RN6Jwmo`) from `packaging/build_client_package.py` and `packaging/verify_clean_windows.py`, replacing them with regex patterns.
2. **Removed hardcoded developer paths** (`C:\Users\NOUR SOFT\...`, `E:\BridgeTrafficAI_BuildTemp`, `E:\Anaconda`) from packaging scripts and legacy reports.
3. **Re-enabled XSRF and CORS protection** in `packaging/templates/streamlit_config.toml` and added hardened root `.streamlit/config.toml`.
4. **Eliminated raw HTML interpolation of LLM output** in `src/ui_components.py`.

---

## 3. Operational Security Recommendations

- **Gemini API Privacy Notice:** When a user provides a `GEMINI_API_KEY`, anonymized summary tables (top 15 evidence rows + headline metrics) are sent to Google's Gemini API. Users operating under strict client NDAs should verify API data-retention terms or run in offline deterministic mode (which requires zero external network calls).
- **Local Key Storage:** Optional user-entered keys saved via the sidebar are stored locally in `%LOCALAPPDATA%\BridgeTrafficAI\user_gemini_config.json` (never inside the repository).
