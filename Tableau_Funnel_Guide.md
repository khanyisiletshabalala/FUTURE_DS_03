# 📊 Tableau Funnel Dashboard — Step-by-Step Guide
### FUTURE_DS_03 | Marketing Funnel & Conversion Analysis

---

## Prerequisites
- Tableau Public: https://public.tableau.com/en-us/s/download
- Dataset: `data/olist_mql_dataset.csv`
- Colours: Teal `#0D9488` | Green `#16A34A` | Dark Grey `#374151` | White `#FFFFFF`

---

## Step 1 — Connect to Data
1. Open Tableau → **Connect → Text File**
2. Select `olist_mql_dataset.csv`
3. Verify 8,000 rows loaded
4. Set `first_contact_date` as **Date** field
5. Rename `origin` → `Channel` for clarity

---

## Step 2 — Create Calculated Fields

**Month-Year Label**
```
DATENAME('month', [First Contact Date]) + " " + STR(YEAR([First Contact Date]))
```

**Channel (Cleaned)**
```
IF [Origin] = "other_publicities" THEN "other"
ELSEIF ISNULL([Origin]) THEN "unknown"
ELSE [Origin]
END
```

**MQL Share %**
```
COUNT([Mql Id]) / TOTAL(COUNT([Mql Id]))
```

**Funnel Stage Volumes** (create as parameters or calculated fields):
- Website Visits: `760409`
- Leads: `20194`
- MQLs: `COUNT([Mql Id])` → shows as 8,000
- SQLs: `2599`
- Closed Won: `672`

---

## Step 3 — Chart 1: Funnel Bar (Horizontal)

1. Create a manual data source or use a Union with the funnel stages
2. Drag **Stage** to Rows
3. Drag **Volume** to Columns
4. Mark type: **Bar**
5. Color: Teal `#0D9488` — gradient lighter to darker top to bottom
6. Sort: descending by Volume (Visits at top, Closed at bottom)
7. Add **Volume** to Label
8. Title: `Marketing Conversion Funnel`

---

## Step 4 — Chart 2: Monthly MQL Trend (Line)

1. Drag **MONTH(First Contact Date)** to Columns (continuous)
2. Drag **Count(MQL ID)** to Rows
3. Mark type: **Line** → Color: Green `#16A34A`, width = thick
4. Add markers (circle)
5. Title: `Monthly MQL Volume — Jun 2017 to May 2018`
6. Format Y-axis: number, comma separated

---

## Step 5 — Chart 3: MQL Volume by Channel (Bar)

1. Drag **Channel** to Rows
2. Drag **COUNT(MQL ID)** to Columns
3. Mark type: **Bar** → Color: Teal
4. Sort descending
5. Add labels showing count
6. Title: `MQL Volume by Acquisition Channel`

---

## Step 6 — Chart 4: Channel Conversion Rates (Grouped Bar)

1. Create a data source with channel conversion rates (from the Excel Pivot Analysis sheet)
2. Drag **Channel** to Columns
3. Drag **Rate** to Rows
4. Drag **Rate Type** (MQL→SQL vs SQL→Close) to Color
5. Mark type: **Bar**
6. Colors: Green for MQL→SQL, Teal for SQL→Close
7. Title: `Channel Conversion Rates: MQL→SQL vs SQL→Close`

---

## Step 7 — Chart 5: Quarterly MQL Volume (Bar)

1. Drag **QUARTER(First Contact Date)** to Columns (discrete)
2. Drag **YEAR(First Contact Date)** to Color
3. Drag **COUNT(MQL ID)** to Rows
4. Mark type: **Bar**
5. Colors: Q2 2017 = light teal, Q3/Q4 2017 = teal, Q1/Q2 2018 = green
6. Title: `Quarterly MQL Volume`

---

## Step 8 — Chart 6: Top Landing Pages (Bar)

1. Drag **Landing Page ID** to Rows
2. Drag **COUNT(MQL ID)** to Columns
3. Apply Top 10 filter: Filters → Top → By field → Top 10 by COUNT
4. Mark type: **Bar** → Color: Dark Grey `#374151`
5. Title: `Top 10 Landing Pages by MQL Volume`

---

## Step 9 — Build the Dashboard

Layout:
```
┌────────────────────────────────────────────────────────┐
│  TITLE + KPI text boxes                                │
│  Visits: 760,409 | MQLs: 8,000 | SQLs: 2,599 | Won: 672│
├──────────────────────┬─────────────────────────────────┤
│  Funnel Bar Chart    │  Monthly MQL Line Chart         │
├──────────────────────┼─────────────────────────────────┤
│  Channel Volume Bar  │  Channel Conversion Grouped Bar │
├──────────────────────┼─────────────────────────────────┤
│  Quarterly Bar       │  Top Landing Pages Bar          │
└──────────────────────┴─────────────────────────────────┘
```

- Background: Dark Grey `#1A1A2E` or White `#FFFFFF`
- Publish to Tableau Public → copy URL → paste in README

---

## ✅ Verification Checklist

- [ ] Total MQLs = 8,000
- [ ] Organic Search = largest channel (2,296 MQLs)
- [ ] Referral = highest converting channel
- [ ] Q1 2018 = largest quarter (3,343 MQLs)
- [ ] Top landing page = 912 MQLs
- [ ] End-to-end conversion = 0.09%

---

## 🎨 Colour Reference

| Colour | Hex | Use |
|---|---|---|
| Teal | `#0D9488` | Primary accent, bars |
| Green | `#16A34A` | Secondary accent, lines |
| Dark Grey | `#374151` | Text, headers |
| White | `#FFFFFF` | Backgrounds |
| Light Grey | `#F3F4F6` | Alternating rows |
| Red | `#EF4444` | Drop-off / negative |
| Amber | `#F59E0B` | Warning indicators |

---

*Guide for FUTURE_DS_03 | Future Interns DS&A Track*
