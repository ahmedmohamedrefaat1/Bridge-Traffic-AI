# Data Dictionary & Analytical Methodology

## 1. Study Scope & Source Integrity

- **Location:** El-Salab Bridge (Sandoub – El-Siniya), Mansoura, Egypt (`كوبري السلاب — سندوب – الصينية`)
- **Survey Window:** 6 days, **12 October 2026 to 17 October 2026** (daytime hourly slots between 07:00 and 17:00)
- **Primary Source:** `inputs/Traffic_Survey_Combined.xlsx` (`96` validated survey rows, `18` columns)
- **Integrity Verification:** All 5 reference files in `inputs/` are verified read-only via SHA-256 checksums in `input_manifest.json`.

---

## 2. Primary Survey Schema (`Traffic_Survey_Combined.xlsx`)

| Column (Arabic) | English Description | Type | Analytical Rule |
|---|---|---|---|
| `م` | Row sequence number | Integer | Source identifier |
| `التاريخ` | Observation date (`2026-10-12` .. `2026-10-17`) | Date | Mapped to `DimDate` (6 rows) |
| `اسم الراصد` | Raw field observer name | String (PII) | Anonymized at load time to `معرف_الراصد_المعمى` (`راصد #01`..`راصد #15`); excluded from AI payloads and CSV exports |
| `الفترة الزمنية` | 60-minute Arabic clock interval (e.g. `12:00 م - 01:00 م`) | String | Parsed to start/end minutes; validated to exact 60-min duration |
| `سيارات ملاكي` | Private Cars | Integer (`>= 0`) | Vehicle Category #1 (`63,559` total, `49.75%`) |
| `ميكروباص وأجرة` | Microbus & Taxi | Integer (`>= 0`) | Vehicle Category #2 (`29,527` total, `23.11%`) |
| `أتوبيسات نقل` | Transport Buses | Integer (`>= 0`) | Vehicle Category #3 |
| `نقل خفيف وسوزوكي` | Light Transport & Suzuki | Integer (`>= 0`) | Vehicle Category #4 |
| `نقل ثقيل وتريلات` | Heavy Transport & Trailers | Integer (`>= 0`) | Vehicle Category #5 (`7,478` total, `5.85%`) |
| `موتوسيكلات ودراجات` | Motorcycles & Bicycles | Integer (`>= 0`) | Vehicle Category #6 |
| `توك توك وتروسيكل` | Tuk-Tuk & Tricycle | Integer (`>= 0`) | Vehicle Category #7 |
| `custom_1792135578939` | Unnamed Category (preserved) | Integer (`>= 0`) | Vehicle Category #8 (`30` vehicles across rows `B-29`..`B-33` on `2026-10-16`, Dir 2) |
| `مجموع المركبات` | Row vehicle sum | Integer | Verified equal to sum of the 8 vehicle category columns |
| `مشاة (عبور المشاة)` | Pedestrian crossing events | Integer (`>= 0`) | Independent KPI (`24,342` total); does **not** separate bridge deck vs surface crossings |
| `مجموع المشاة` | Pedestrian sum copy | Integer | Verified equal to `مشاة (عبور المشاة)` |
| `الإجمالي العام` | Row arithmetic checksum | Integer | Audit checksum ONLY (`152,111`); **prohibited** as an analytical traffic KPI |
| `اتجاه_الحصر` | Traffic direction | String | Mapped to `DimDirection` (`1 = Sandoub → El-Siniya`, `2 = El-Siniya → Sandoub`) |
| `SourceRowKey` | Unique row identifier (`A-01`..`A-52`, `B-01`..`B-44`) | String | Primary key (`96` unique values) |

---

## 3. Star Schema Tables (`src/semantic_model.py`)

| Table | Rows | Grain | Purpose |
|---|---:|---|---|
| `DimDate` | 6 | 1 row per calendar date | Calendar attributes & Arabic/English weekday labels |
| `DimDirection` | 2 | 1 row per direction | Standardized direction keys (`1`, `2`) and bilingual labels |
| `DimPeriod` | 10 | 1 row per 60-min slot | Chronologically ordered period definitions (`420`..`960` min) |
| `DimVehicleCategory` | 8 | 1 row per vehicle class | Ordered vehicle classification including `custom_1792135578939` |
| `FactVehicleCount` | 768 | `96` rows × `8` classes | Unpivoted vehicle counts preserving all zero cells |
| `FactPedestrianCount` | 96 | 1 row per survey record | Independent pedestrian crossing counts |
| `FactCoverage` | 81 | 1 row per observed `(date, dir, period)` | Canonical denominator (`60` minutes per observed slot, collapsing `15` multi-observer slots) |
| `FactPeriodSummary` | 81 | 1 row per observed `(date, dir, period)` | Pre-aggregated period metrics, matched-window flags, and category totals |

---

## 4. Key Methodological Definitions

1. **Multi-Observer Consolidation:** When two observers counted the same `(date, direction, period)` (`15` periods / `30` raw rows), counts are summed while observation time remains `1` hour (`60` minutes) in `FactCoverage`.
2. **Matched Common Windows (`38` hours):** Only `(date, period)` slots observed in **both** directions are included in fair head-to-head volume comparisons (`65,279` vs `53,521` vehicles, `+11,758` / `+21.97%`).
3. **Simultaneous High Co-Activity (P75):** Direction-specific 75th percentile thresholds (`>= 2,113` vehicles and `>= 563` pedestrians in Dir 1; `>= 1,730.25` vehicles and `>= 281` pedestrians in Dir 2) identify `9` priority operational windows (`4` in Dir 1, `5` in Dir 2).
4. **Statistical Outliers (Tukey 1.5×IQR):** Applied to hourly vehicle totals to separate isolated spikes (`4,425` veh/hr on Oct 14, 12–1 PM) from sustained daily peak patterns (`01:00–02:00 PM`).
5. **Counter Operation Audit Logs (`68,196` events):** Embedded in the Power BI reference model; `sum(delta) = 151,810` vs `152,111` summary checksum (`diff = 301`: `300` ledger state jump in `B-33` + `1` unit in `A-24`).
