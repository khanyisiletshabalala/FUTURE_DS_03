# 📋 Google Sheets Guide — Funnel Analysis
### FUTURE_DS_03 | Marketing Funnel & Conversion Analysis

---

## Step 1 — Upload Dataset
1. sheets.google.com → New → Upload → `olist_mql_dataset.csv`
2. Rename tab: **Raw Data**
3. Freeze Row 1

---

## Step 2 — Add Helper Columns

| Header | Formula |
|---|---|
| Year | `=YEAR(B2)` |
| Month | `=MONTH(B2)` |
| Month Name | `=TEXT(B2,"mmm yyyy")` |
| Quarter | `="Q"&INT((MONTH(B2)-1)/3+1)&" "&YEAR(B2)` |
| Channel Clean | `=IF(OR(D2="other",D2="other_publicities"),"other",IF(D2="","unknown",D2))` |

---

## Step 3 — Pivot: MQLs by Channel
1. Insert → Pivot Table → New Sheet → **Pivot Channel**
2. Rows: Channel Clean | Values: MQL ID (COUNTA)
3. Sort descending

---

## Step 4 — Pivot: Monthly Trend
1. Insert → Pivot Table → New Sheet → **Pivot Monthly**
2. Rows: Month Name | Values: MQL ID (COUNTA)
3. Sort by Month number

---

## Step 5 — Pivot: Quarterly
1. Insert → Pivot Table → New Sheet → **Pivot Quarterly**
2. Rows: Quarter | Values: MQL ID (COUNTA)

---

## Step 6 — Funnel Summary Table (Manual)

Create a **Funnel Summary** sheet with this table:

| Stage | Volume | Drop-off % | Stage Conv. % |
|---|---|---|---|
| Website Visits | 760,409 | — | 100% |
| Leads Generated | 20,194 | 97.3% | 2.7% |
| MQLs | 8,000 | 60.4% | 39.6% |
| SQLs | 2,599 | 67.5% | 32.5% |
| Closed Won | 672 | 74.2% | 25.8% |

Use `=B3/B2` style formulas for drop-off % (not hardcoded).

---

## Step 7 — Charts
- **Funnel bar**: Select funnel table → Insert → Chart → Bar
- **Monthly line**: Select pivot monthly → Insert → Chart → Line → Color: Teal
- **Channel bar**: Select pivot channel → Insert → Chart → Bar → Color: Green

---

## ✅ Verification Totals

| Metric | Value |
|---|---|
| Total MQLs | 8,000 |
| Organic Search MQLs | 2,296 |
| Paid Search MQLs | 1,586 |
| Social MQLs | 1,350 |
| Q1 2018 MQLs | 3,343 |
| Top Landing Page | 912 MQLs |

---

*Guide for FUTURE_DS_03 | Future Interns DS&A Track*
