# Performance Benchmark & Optimization Report

**Project:** Bridge Traffic & Pedestrian AI Data Analyst  
**Environment:** Windows · Python 3.12.10 · Streamlit 1.69.0 · Pandas 2.3.3 · Plotly 6.9.0  
**Measurement Date:** 2026-12-23

---

## 1. Measured Component Latency (Actual Benchmarks)

All timings below were measured directly via `time.perf_counter()` and `tracemalloc` on the actual workspace dataset (`inputs/Traffic_Survey_Combined.xlsx` + `inputs/Traffic_Arabic_PowerBI_Enhanced.zip`):

| Operation | Cold Execution | Warm / Cached | Notes |
|---|---:|---:|---|
| `verify_input_manifest()` (5 files SHA-256) | `180.50 ms` | `< 0.01 ms` | Cached via `@lru_cache(maxsize=1)` |
| `load_raw_survey_df()` (96 rows + validation) | `318.60 ms` | `< 0.01 ms` | Cached via `@lru_cache(maxsize=1)` |
| `build_semantic_model()` (Star Schema, 8 tables) | `651.95 ms` | `< 0.01 ms` | Cached via `@lru_cache(maxsize=1)` |
| `load_audit_operation_logs_df()` (68,196 rows, gzip/JSON) | `2,248.05 ms` | `< 0.01 ms` | Lazy-loaded only in View 5 / audit queries; cached |
| `compute_all_powerbi_measures()` (41 DAX measures) | `66.41 ms` | — | Pure Pandas/Python computation |
| `answer_user_question()` (offline NL + Plotly chart) | `696.75 – 989.96 ms` | — | Includes tool execution, narrative build, and Plotly figure |
| **Peak Traced Memory (`tracemalloc`)** | **`147.38 MB`** | — | Includes decoded 68,196-row audit log DataFrame |

---

## 2. Optimizations Implemented & Measured Impact

1. **Removed Unused Rerun Computation (`app.py`):**
   - Previously, `full_kpis = compute_kpis(FilterScope(), model)` executed on every Streamlit rerun despite never being referenced anywhere in `app.py`. Removed.
2. **Session-Cached Initial Showcase Query (`app.py`):**
   - Previously, View 1 (`Ask Your Data`) re-executed `answer_user_question()` (~700–990 ms) on every UI interaction before a user submitted a question.
   - Added a session-state cache keyed by `(active_scope, lang_choice)`.
3. **Measured Before/After Impact:**
   - **Streamlit Warm Rerun (`AppTest`):** Dropped to **`184.58 ms`** (vs ~950+ ms uncached welcome rerun), with `0` exceptions and `0` deprecation warnings.
   - **Full 46-Test Pytest Suite Runtime:** Improved from **`23.27s`** to **`15.90s`** (**31.7% faster**).

---

## 3. Caching & Scalability Architecture

- Read-only data loaders (`verify_input_manifest`, `load_raw_survey_df`, `load_audit_operation_logs_df`, `load_profiling_metadata`, `build_semantic_model`) all use `@lru_cache(maxsize=1)`, ensuring disk I/O and gzip decompression happen at most once per server process.
- Because the 68,196-row `AuditOperationLogs` table is lazy-loaded only when inspecting audit logs, initial application startup avoids the 2.25s decompression cost completely.
