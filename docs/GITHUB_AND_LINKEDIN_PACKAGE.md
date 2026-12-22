# GitHub & LinkedIn Publication Package

**Owner:** Ahmed Mohamed Refaat  
**GitHub:** https://github.com/ahmedmohamedrefaat1  
**LinkedIn:** https://www.linkedin.com/in/ahmedmohamedrefaat1/

---

## Part 1 — GitHub Publication Metadata

### Recommended Repository Name
`bridge-traffic-ai-analyst`

### Repository Description (<= 160 chars)
`Bilingual (Arabic RTL / English) Streamlit & Gemini AI traffic and pedestrian analytics platform with a Power BI-reconciled Star Schema and guarded Python tools.`

### Recommended GitHub Topics
`streamlit`, `python`, `data-analytics`, `plotly`, `google-gemini`, `ai-analyst`, `star-schema`, `power-bi`, `traffic-analysis`, `bilingual`, `arabic-rtl`, `pydantic`, `pytest`

### Recommended License
**MIT License** (included in `LICENSE` at repository root).

### Recommended Clean Commit Structure
```bash
git init
git add .gitignore .env.example .streamlit/config.toml LICENSE pytest.ini requirements.txt run_windows.bat input_manifest.json
git commit -m "chore: initialize project configuration, license, and ignore rules"

git add src/ app.py
git commit -m "feat: implement Star Schema metrics engine, guarded AI analyst, and bilingual Streamlit UI"

git add packaging/
git commit -m "feat(packaging): add zero-dependency Windows launcher and installer build scripts"

git add tests/
git commit -m "test: add baseline Power BI reconciliation, Pydantic security, NL query, and AppTest suites"

git add docs/ reports/ screenshots/ README.md
git commit -m "docs: add architecture, data dictionary, verification reports, screenshots, and README"
```

### Release Notes (`v1.0.0`)
- **Bilingual AI Data Analyst (`Ask Your Data`):** Supports Arabic (RTL) and English (LTR) natural-language queries with conversational follow-up memory, 8 Pydantic-validated Python tools, optional Google Gemini grounded narrative synthesis, dynamic Plotly charts, and CSV evidence downloads.
- **100% Power BI Semantic Model Reconciliation:** Reproduces all 41 Power BI DAX measures across `81` observed direction-hours, `38` matched common hours (`+21.97%` directional differential), `127,769` vehicles, `24,342` independent pedestrian crossings, and `9` P75 co-activity windows.
- **Security & Governance Hardening:** Prompt-injection and PII guardrails, observer anonymization, HTML-escaped UI rendering, XSRF/CORS protection, and zero hardcoded secrets or machine paths.
- **Automated Verification:** Full `pytest` suite including Power BI JSON oracle reconciliation, 27 exploratory NL queries, security hygiene checks, and Streamlit `AppTest` UI smoke tests.

### Pre-Push Publishing Checklist
- [x] `README.md` complete with verified metrics, architecture diagram, screenshots, and setup instructions
- [x] `.gitignore` excludes `inputs/`, `.env`, `.streamlit/secrets.toml`, `.venv/`, `__pycache__/`
- [x] `.env.example` contains placeholder only (zero real keys)
- [x] Zero hardcoded secrets or local developer paths in tracked files
- [x] All automated tests passing (`pytest`)
- [x] `LICENSE` file present (MIT)
- [ ] **Manual User Action:** Create repository `bridge-traffic-ai-analyst` on GitHub and push when ready (`git remote add origin https://github.com/ahmedmohamedrefaat1/bridge-traffic-ai-analyst.git && git push -u origin main`)
- [ ] **Data Privacy Decision:** Confirm `inputs/` remains excluded from GitHub (default via `.gitignore`) to protect client survey files, or provide a sanitized/synthetic sample dataset if a public live demo is desired later.

---

## Part 2 — LinkedIn Project Entry (Copy-Paste Ready)

### 1. Project Title
**Bridge Traffic & Pedestrian AI Data Analyst (Streamlit + Gemini + Power BI Reconciliation)**

### 2. Project Description
Built a bilingual (Arabic-first RTL & English) traffic and pedestrian analytics platform for a 6-day field survey at El-Salab Bridge (Sandoub – El-Siniya), covering 96 validated survey records, 81 observed direction-hours, 127,769 vehicles across 8 classes, and 24,342 independent pedestrian crossings.

Key engineering and analytical highlights:
• **Deterministic Star Schema & Power BI Reconciliation:** Modeled DimDate, DimDirection, DimPeriod, DimVehicleCategory, FactVehicleCount, FactPedestrianCount, and FactCoverage in Python, reconciling 100% against all 41 Power BI DAX measures and 68,196 counter operation audit logs.
• **Guarded Bilingual AI Data Analyst ("Ask Your Data"):** Designed 8 Pydantic-validated analytical tools with conversational follow-up memory, prompt-injection/PII guardrails, optional Google Gemini grounded narrative synthesis (google-genai SDK), and an offline deterministic bilingual narrator.
• **Methodological Rigor:** Enforced strict unit separation (never summing vehicles and pedestrians), matched 38-hour fair directional comparisons (+21.97% volume differential), Tukey 1.5×IQR outlier detection vs recurring peak analysis, and P75 simultaneous co-activity windows (9 priority hours).
• **Interactive Visuals & Quality Assurance:** Built 10+ bilingual Plotly visualizations, a What-If bridge diversion simulator, an editable data dictionary, a 2-observer field protocol CSV template, and a comprehensive pytest + Streamlit AppTest verification suite.

### 3. Skills
`Python` · `Streamlit` · `Data Analytics` · `Plotly` · `Pandas` · `Pydantic` · `Google Gemini API` · `Power BI` · `Star Schema Modeling` · `Data Quality & Governance` · `Pytest` · `Prompt Engineering`

### 4. Project Link
`https://github.com/ahmedmohamedrefaat1/bridge-traffic-ai-analyst`

### 5. Recommended Media to Attach
1. `screenshots/01_ask_your_data_ar.png` — Bilingual AI Data Analyst with 5-part verified response and dynamic Plotly chart
2. `screenshots/02_executive_summary_en.png` — Executive Dashboard with KPI cards and matched 38-hour comparison
3. `screenshots/03_pedestrians_coactivity.png` — P75 Simultaneous Co-Activity Scatter & Bridge What-If Simulator
4. `screenshots/04_data_quality_qa.png` — Power BI 12-Check Reconciliation & Audit Log Verification

---

## Part 3 — LinkedIn Announcement Post (Copy-Paste Ready)

Most AI analytics demos let an LLM guess numbers directly from raw spreadsheets — which is risky when stakeholders rely on exact figures for operational decisions.

I recently completed the **Bridge Traffic & Pedestrian AI Data Analyst**, a bilingual (Arabic RTL & English) analytical application built with Python, Streamlit, Plotly, Pydantic, and optional Google Gemini synthesis for a 6-day bridge traffic and pedestrian field survey (96 records, 81 observed direction-hours, 127,769 vehicles, and 24,342 pedestrian crossings).

**The Problem:**
Field traffic surveys often suffer from uneven observation hours across directions, multi-observer overlaps, unnamed vehicle categories, and the temptation to mix incompatible units (vehicles + pedestrians). Stakeholders needed both an executive dashboard and a natural-language analyst that could answer new questions accurately without hallucinating numbers or ignoring data limitations.

**The Solution & Implementation:**
• **Star Schema Reconciled with Power BI:** Built an immutable Star Schema in Python (`DimDate`, `DimDirection`, `DimPeriod`, `DimVehicleCategory`, `FactVehicleCount`, `FactPedestrianCount`, `FactCoverage`) that reconciles 100% against all 41 Power BI DAX measures and audits 68,196 raw counter click logs.
• **Deterministic Computation First, LLM Synthesis Second:** User questions in Arabic or English are validated through 8 Pydantic-whitelisted analytical tools before optional Google Gemini synthesis (`google-genai`) formats a structured 5-part executive response (Direct Answer, Numeric Evidence, Insight, Actionable Recommendation, and Material Limitations). When offline or without an API key, a deterministic bilingual narrator delivers the exact same verified results.
• **Fair Comparisons & Guardrails:** Normalizes directional comparisons to the 38 matched common hours (+21.97% differential), separates isolated peak spikes from recurring daily peaks, flags 9 high co-activity windows (P75), anonymizes observer PII, and blocks prompt-injection or unit-mixing queries.
• **End-to-End Verification:** Verified with automated `pytest` suites covering SHA-256 input integrity, Power BI JSON oracle reconciliation, 27 exploratory NL queries, security hygiene, and Streamlit `AppTest` UI smoke tests.

**Key Lesson Learned:**
Pairing strict semantic modeling and Pydantic tool contracts with LLMs gives you the best of both worlds: natural-language accessibility for non-technical decision-makers with the mathematical auditability of a BI semantic model.

Explore the full architecture, documentation, and test suite on GitHub:
https://github.com/ahmedmohamedrefaat1/bridge-traffic-ai-analyst

#DataAnalytics #Python #Streamlit #AI #GoogleGemini #PowerBI #DataEngineering #Plotly #PortfolioProject
