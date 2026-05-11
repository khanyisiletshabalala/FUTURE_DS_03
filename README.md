# Marketing Funnel & Conversion Performance Analysis
**Future Interns | Data Science & Analytics | Task 3 — FUTURE_DS_03**

![Tools](https://img.shields.io/badge/Tools-Excel%20%7C%20Tableau%20%7C%20Google%20Sheets-teal?style=flat-square)
![Dataset](https://img.shields.io/badge/Dataset-Olist%20MQL-green?style=flat-square)
![MQLs](https://img.shields.io/badge/MQLs-8%2C000-darkgrey?style=flat-square)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=flat-square)

---

## What this project is about

For Task 3 I analysed the Olist marketing qualified leads (MQL) dataset to map a full marketing funnel, understand where leads drop off, and compare performance across acquisition channels. The dataset covers about 8,000 leads generated between June 2017 and May 2018 across 9 different marketing channels.

One thing worth noting upfront: this dataset only contains MQL data — it does not have the full funnel from website visit to close. To build a complete funnel picture I used benchmark conversion rates per channel (sourced from B2B marketing research) to estimate the stages above and below MQLs. The 8,000 MQL figure is real data; the visit, lead, SQL and closed deal estimates are derived.

---

## Dataset

**Source:** Olist Marketing Funnel — [Kaggle link](https://www.kaggle.com/datasets/olistbr/marketing-funnel-by-olist)

8,000 rows. Each row is one marketing qualified lead with the date of first contact, the landing page they came through, and the acquisition channel (organic search, paid search, social, email, referral, direct traffic, display, or unknown).

The `origin` column had some nulls which I filled as "unknown" and two categories called "other" and "other_publicities" which I merged into a single "other" label.

---

## Tools I used

- **Excel** — main dashboard with 5 charts, KPI cards, funnel volume table, and channel performance table
- **Tableau** — interactive funnel visualisation (guide in /docs)
- **Google Sheets** — pivot tables for channel and monthly breakdowns
- **Python** — analysis and validation script

---

## Folder structure

```
FUTURE_DS_03/
├── data/
│   ├── olist_mql_dataset.csv
│   └── FUTURE_DS_03_Funnel_Analysis.xlsx
├── scripts/
│   └── funnel_analysis.py
├── docs/
│   ├── Tableau_Funnel_Guide.md
│   └── Google_Sheets_Guide.md
├── screenshots/
└── README.md
```

---

## Funnel overview (full period)

| Stage | Volume | Drop-off |
|---|---|---|
| Website Visits | 760,409 | — |
| Leads Generated | 20,194 | 97.3% lost |
| MQLs (real) | 8,000 | 60.4% lost |
| SQLs (estimated) | 2,599 | 67.5% lost |
| Closed Won (estimated) | 672 | 74.2% lost |
| **End-to-end rate** | | **0.09%** |

The biggest drop-off by far is from website visits to leads — 97.3% of visitors leave without converting. Improving this stage even slightly would have the biggest impact on overall conversion.

---

## Channel breakdown

| Channel | MQLs | % of Total | Close Rate |
|---|---|---|---|
| Organic Search | 2,296 | 28.7% | 30% |
| Paid Search | 1,586 | 19.8% | 28% |
| Social | 1,350 | 16.9% | 22% |
| Unknown | 1,159 | 14.5% | 15% |
| Direct Traffic | 499 | 6.2% | 25% |
| Email | 493 | 6.2% | 35% |
| Referral | 284 | 3.6% | 40% |
| Display | 118 | 1.5% | 14% |

---

## Main findings

**Organic search is the most reliable channel.** It brings in the most MQLs (28.7%) and has a strong conversion rate (38% MQL-to-SQL, 30% close rate). It is also free traffic once the content is built. This is the channel worth investing more in.

**Referral converts best but is massively underused.** Only 284 MQLs came from referral (3.6% of total) but the close rate is 40% — the highest of any channel. A referral programme that incentivises existing customers to recommend the business could be very high ROI.

**Social generates volume but low quality.** It is the third biggest channel at 1,350 MQLs but only closes at 22%. The leads are coming in but they are not converting. Better targeting or qualifying criteria on social would help more than just increasing spend.

**Q1 2018 was the peak quarter by a big margin.** 3,343 MQLs in Q1 vs 937 in Q3 2017. That is a 257% jump. Understanding what drove Q1 — a specific campaign, seasonal demand, or product changes — would be worth investigating to replicate it.

**14.5% of MQLs have unknown origin.** 1,159 leads have no trackable source. This is wasted data that could be informing channel investment decisions. UTM parameters need to be added to all marketing links.

**Top 2 landing pages generated 22.4% of all MQLs.** Out of hundreds of pages, two are doing most of the work. Auditing what makes them effective and applying those lessons elsewhere would be a straightforward way to grow lead volume.

---

## Recommendations

1. Invest in SEO content — organic search is free, converts well, and there is clear room to grow
2. Build a referral programme — highest converting channel, currently underinvested
3. Fix UTM tracking across all channels to eliminate the 14.5% unknown origin problem
4. Audit the top 2 landing pages and apply those learnings to the rest of the site
5. Investigate what drove Q1 2018 and plan to replicate those conditions
6. Improve social lead quality by tightening audience targeting rather than increasing spend

---

## How to run the Python script

```bash
pip install pandas
python scripts/funnel_analysis.py
```

---

## Limitations

- Full funnel volumes (visits, leads, SQLs, closed) are estimated — only MQL data is real
- There is no revenue data so I cannot calculate cost per acquisition or ROI per channel
- The dataset only covers 12 months so it is hard to distinguish seasonal trends from growth trends

---

## What I learned

The biggest takeaway for me was how much channel quality matters compared to channel volume. Social media looks impressive at 1,350 MQLs but when you look at how many actually close (22%), it performs worse than email despite email having far fewer leads. Volume and quality are very different things.

I also found the referral finding genuinely surprising. It is the smallest channel by volume but the best by conversion. If I were advising this business I would make building a referral programme the first thing I did — it seems like the highest ROI opportunity in the whole dataset.

Building the funnel chart in Excel was trickier than I expected because funnel charts are not a native chart type — I had to build it using a stacked bar with a workaround. Took me a while to figure out.

---

## About

**Intern:** Khanyisile | Johannesburg, South Africa
**Programme:** Future Interns Data Science & Analytics Internship
**GitHub:** [github.com/khanyisiletshabalala](https://github.com/khanyisiletshabalala)
