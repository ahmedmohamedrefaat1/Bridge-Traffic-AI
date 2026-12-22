# Technical Interview Preparation — Bridge Traffic & Pedestrian AI Data Analyst

This guide prepares **Ahmed Mohamed Refaat** to explain, defend, and discuss every architectural, analytical, engineering, and security decision in **Bridge Traffic & Pedestrian AI Data Analyst**.

---

## 1. Architecture & System Design Questions

### Q1: Why did you separate deterministic Python calculations from the LLM (Google Gemini) instead of letting Gemini query the Excel file or write Pandas code on the fly?
**Model Answer:**
In analytical and engineering decision-making (such as municipal traffic studies), numerical hallucinations or silent unit-mixing errors destroy stakeholder trust. Instead of giving an LLM unconstrained code execution or raw CSV access, I designed a **two-layer architecture**:
1. **Deterministic Computation Layer:** A Star Schema (`src/semantic_model.py`) + Metrics Engine (`src/metrics_engine.py`) reconciled 100% against all 41 Power BI DAX measures, exposed through **8 Pydantic-validated tools** (`src/analysis_tools.py`).
2. **Grounded Synthesis Layer (`src/ai_orchestrator.py`):** User questions are routed to the validated Python tool first. Only the **anonymized, pre-computed headline metrics and top evidence rows** are passed to Gemini (`google-genai` SDK) to generate a 5-part executive response in Arabic or English. If no API key is configured or the API fails, a deterministic bilingual narrator produces the exact same verified numbers offline.

### Q2: How does your Star Schema in Python mirror Power BI (`Traffic.SemanticModel`), and why did you build `FactCoverage` separately?
**Model Answer:**
The raw survey has `96` rows, but `15` `(date, direction, period)` slots were counted by two observers simultaneously (`30` raw rows). If you divide total vehicles (`127,769`) by `96` rows, you understate hourly traffic intensity. By modeling `FactCoverage` at the grain of `1` row per observed `(date, direction, period)` (`81` rows = `43` in Dir 1 + `38` in Dir 2, each representing `60` minutes), every hourly mean uses the true temporal denominator (`127,769 / 81 = 1,577.40` veh/hr), matching Power BI to 7+ decimal places.

---

## 2. Data Analytics & Domain Methodology Questions

### Q3: Why wasn't comparing raw totals (`74,248` vs `53,521`) sufficient to compare the two bridge directions?
**Model Answer:**
Because observation coverage was asymmetric: `Sandoub → El-Siniya` was observed for `43` hours whereas `El-Siniya → Sandoub` was observed for `38` hours (including `5` extra hours observed only in Direction 1). To make a fair, bias-free comparison, I implemented two complementary normalizations:
1. **Hourly Intensity:** `1,726.70` vs `1,408.45` veh/hr across all observed hours.
2. **Matched Common Windows (`38` identical date-period slots):** `65,279` vs `53,521` vehicles — proving Direction 1 genuinely carries **`+11,758` more vehicles (`+21.97%`)** even after eliminating coverage bias.

### Q4: How do you distinguish a single-hour spike from a recurring daily peak pattern?
**Model Answer:**
The highest single-hour observation was `4,425` vehicles on Wednesday `2026-10-14` (`12:00–01:00 PM`, Sandoub → El-Siniya), which Tukey's `1.5×IQR` check flags as a statistical outlier. However, when aggregating hourly averages across all observed days (`compute_period_profile`), the **recurring daily peak** is **`01:00–02:00 PM`** (`2,141.60` veh/hr across 5 days in Dir 1 and `1,663.75` veh/hr across 4 days in Dir 2). Presenting both prevents planners from over-sizing interventions around a single anomalous hour.

### Q5: Why do you refuse to sum vehicles and pedestrian crossings together?
**Model Answer:**
Vehicles (`127,769`) and pedestrian crossings (`24,342`) are physically incompatible units. Although the raw spreadsheet contains an audit checksum column (`الإجمالي العام = 152,111`), using it as a KPI distorts both traffic volume and pedestrian risk. Instead, the system enforces strict separation in the Star Schema and analyzes vehicle-pedestrian interaction via **Simultaneous High Co-Activity (P75)** — identifying the `9` direction-hour windows (`4` in Dir 1, `5` in Dir 2) where both vehicles and pedestrians simultaneously exceed their direction's 75th percentile.

### Q6: How did you handle the `68,196` counter operation logs (`AuditOperationLogs`) and the `301`-unit discrepancy?
**Model Answer:**
The Power BI reference archive embeds `68,196` raw counter click events (`+1`, `-1`, `+2`) whose net delta is `151,810` vs the `152,111` combined summary checksum (`diff = 301`). Our loader decodes these logs strictly for audit reconciliation — never adding them to street counts — and traces the exact `301`-unit difference to two documented exceptions: a `300`-unit ledger state jump in record `B-33` (device `d_m7f4be0l` session resume) and a `1`-unit difference in `A-24`.

---

## 3. Software Engineering, Security & Testing Questions

### Q7: How do you defend the AI Analyst against prompt injection, code injection, and PII leakage?
**Model Answer:**
Defense-in-depth across four layers:
1. **Prompt-Injection & PII Guardrail (`src/ai_orchestrator.py`):** Regex checks intercept requests attempting to override system instructions, extract `GEMINI_API_KEY`, or reveal raw observer names (`اسم الراصد`), returning a structured refusal.
2. **Pydantic Whitelist Validation (`src/analysis_tools.py`):** Every tool input (`group_by`, `metric`, `dates`, `directions`, `periods`, `categories`) is validated against strict whitelists and forbidden token filters (`__import__`, `eval`, `DROP TABLE`, etc.).
3. **Observer Anonymization (`src/data_loader.py`):** Raw observer names are mapped at load time to `راصد #01`..`راصد #15` and stripped from AI payloads and CSV exports.
4. **UI & Config Hardening (`src/ui_components.py`, `.streamlit/config.toml`):** Dynamic text is HTML-escaped or rendered via safe Streamlit Markdown (no raw AI text inside `unsafe_allow_html=True`), and XSRF/CORS protection remain enabled.

### Q8: How is conversational follow-up memory implemented without relying on an LLM?
**Model Answer:**
`resolve_question_and_execute()` maintains a lightweight `session_context` dictionary tracking `last_tool`, `last_dates`, `last_directions`, `last_periods`, and `last_categories`. When a user asks a short Arabic or English follow-up like `"طب يوم 14؟"` or `"وماذا عن الاتجاه العكسي؟"`, the parser detects the delta (new date or inverted direction), inherits the prior tool and remaining scope filters, and attaches explicit `inherited_context_notes` so the user sees exactly what was carried over.

### Q9: What does your automated test suite verify?
**Model Answer:**
The `pytest` suite covers four dimensions:
1. **Baseline & Power BI Oracle Reconciliation (`tests/test_baseline_qa.py`):** SHA-256 integrity of all 5 input files, Star Schema row counts, all 12 QA checks, and exact numeric reconciliation against all 41 Power BI DAX measures in `calculation_validation.json`.
2. **Pydantic Security & Chart Builders (`tests/test_tools_and_charts.py`):** Invalid dimension/metric rejection, SQL/code injection blocking, execution of all 8 guarded tools, and rendering of all 10 Plotly chart builders in Arabic and English.
3. **Exploratory NL Queries & Guardrails (`tests/test_ai_analyst_queries.py`):** 27 bilingual natural-language queries (including What-If scenarios, false premises, and out-of-range refusals), multi-turn follow-up memory, prompt-injection refusals, and optional live Gemini verification.
4. **Security Hygiene & Streamlit UI Smoke Tests (`tests/test_security_and_ui.py`):** Automated secret/path scanning, XSRF/CORS config verification, local API key storage lifecycle, and Streamlit `AppTest` rendering across all 5 views in Arabic and English.

---

## 4. Limitations & Future Improvements

### Q10: What are the key limitations of the current dataset and system, and how would you extend it?
**Model Answer:**
- **Dataset Limitations:** Only `81` of `120` possible daytime direction-hours were observed (`39` unobserved slots, including Dir 2 on Oct 12); pedestrian counts do not separate bridge-deck vs at-grade surface crossings; no vehicle speeds, queue lengths, crash records, or GPS coordinates exist; and `30` vehicles belong to an unnamed class (`custom_1792135578939`).
- **Planned Extensions:** Implementing the **2-Observer Synchronized Field Protocol** (already templated as a downloadable CSV in the app) to measure true Bridge Capture Rate %, supporting multi-campaign Excel uploads with automated schema validation, and adding automated CI/CD (GitHub Actions) to run `pytest` on every pull request.

---

## 5. Key Areas to Review Before an Interview

- Be ready to explain **exact baseline numbers**: `96` records, `81` observed hours (`43` vs `38`), `38` matched common hours, `127,769` vehicles (`74,248` vs `53,521`, `+21.97%` matched), `24,342` pedestrian crossings, `9` P75 co-activity windows, `68,196` audit log events (`diff = 301`).
- Be ready to walk through the **data flow** from `inputs/Traffic_Survey_Combined.xlsx` → `src/data_loader.py` → `src/semantic_model.py` → `src/metrics_engine.py` → `src/analysis_tools.py` → `src/ai_orchestrator.py` → `app.py`.
- Be ready to discuss **why offline determinism + optional LLM synthesis** is superior to pure LLM-based analytics in high-stakes reporting.
