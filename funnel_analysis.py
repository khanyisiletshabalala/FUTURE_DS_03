# Task 3 - Marketing Funnel & Conversion Analysis
# Dataset: Olist MQL Dataset (Kaggle)
# Author: Khanyisile
# Future Interns - Data Science & Analytics

# pip install pandas before running

import pandas as pd
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'olist_mql_dataset.csv')

print("\nLoading MQL dataset...")

try:
    df = pd.read_csv(DATA_PATH)
    print(f"Loaded {len(df):,} MQL records")
except FileNotFoundError:
    print(f"Couldn't find: {DATA_PATH}")
    print("Make sure olist_mql_dataset.csv is in the /data folder")
    exit()

# parse the date column
df['first_contact_date'] = pd.to_datetime(df['first_contact_date'])

# fill missing origin values with unknown
df['origin'] = df['origin'].fillna('unknown')

# cleaning up the origin column - merging two "other" variants I noticed
def clean_channel(o):
    if o in ['other', 'other_publicities']:
        return 'other'
    return o

df['channel'] = df['origin'].apply(clean_channel)

# date breakdown columns
df['Year']      = df['first_contact_date'].dt.year
df['Month']     = df['first_contact_date'].dt.month
df['Quarter']   = df['first_contact_date'].dt.quarter
df['MonthName'] = df['first_contact_date'].dt.strftime('%b %Y')

total_mqls = len(df)
print(f"\nDate range: {df['first_contact_date'].min().date()} to {df['first_contact_date'].max().date()}")
print(f"Total MQLs: {total_mqls:,}")

# these conversion rates are based on published B2B benchmarks per channel
# I used them to estimate the full funnel since this dataset only has MQL data
funnel_rates = {
    'organic_search':  {'visit_to_lead': 0.032, 'lead_to_mql': 0.45, 'mql_to_sql': 0.38, 'sql_to_close': 0.30},
    'paid_search':     {'visit_to_lead': 0.028, 'lead_to_mql': 0.40, 'mql_to_sql': 0.35, 'sql_to_close': 0.28},
    'social':          {'visit_to_lead': 0.018, 'lead_to_mql': 0.35, 'mql_to_sql': 0.28, 'sql_to_close': 0.22},
    'email':           {'visit_to_lead': 0.055, 'lead_to_mql': 0.52, 'mql_to_sql': 0.42, 'sql_to_close': 0.35},
    'referral':        {'visit_to_lead': 0.048, 'lead_to_mql': 0.58, 'mql_to_sql': 0.48, 'sql_to_close': 0.40},
    'direct_traffic':  {'visit_to_lead': 0.022, 'lead_to_mql': 0.38, 'mql_to_sql': 0.30, 'sql_to_close': 0.25},
    'display':         {'visit_to_lead': 0.012, 'lead_to_mql': 0.25, 'mql_to_sql': 0.18, 'sql_to_close': 0.14},
    'other':           {'visit_to_lead': 0.015, 'lead_to_mql': 0.30, 'mql_to_sql': 0.22, 'sql_to_close': 0.18},
    'unknown':         {'visit_to_lead': 0.012, 'lead_to_mql': 0.28, 'mql_to_sql': 0.20, 'sql_to_close': 0.15},
}

# weighted average rates across all channels
ch_counts = df['channel'].value_counts()
weighted  = {'visit_to_lead': 0, 'lead_to_mql': 0, 'mql_to_sql': 0, 'sql_to_close': 0}
for ch, cnt in ch_counts.items():
    w = cnt / total_mqls
    r = funnel_rates.get(ch, funnel_rates['other'])
    for k in weighted:
        weighted[k] += r[k] * w

# work backwards from MQLs to estimate visits
total_leads  = round(total_mqls / weighted['lead_to_mql'])
total_visits = round(total_leads / weighted['visit_to_lead'])
total_sqls   = round(total_mqls  * weighted['mql_to_sql'])
total_closed = round(total_sqls  * weighted['sql_to_close'])

print("\n" + "-"*60)
print("FULL FUNNEL ESTIMATE")
print("-"*60)
print("(Note: visits, leads and closed deals are estimated from")
print(" benchmark conversion rates - only MQLs are from real data)")
print()

stages = [
    ('Website Visits',   total_visits),
    ('Leads Generated',  total_leads),
    ('MQLs (real data)', total_mqls),
    ('SQLs (estimated)', total_sqls),
    ('Closed Won',       total_closed),
]

prev_vol = None
for stage, vol in stages:
    if prev_vol:
        drop = (prev_vol - vol) / prev_vol * 100
        print(f"  {stage:<25} {vol:>8,}  ({drop:.1f}% drop from previous stage)")
    else:
        print(f"  {stage:<25} {vol:>8,}")
    prev_vol = vol

e2e = total_closed / total_visits * 100
print(f"\n  End-to-end conversion (visit to close): {e2e:.3f}%")

print("\n" + "-"*60)
print("MQL VOLUME BY CHANNEL")
print("-"*60)

for ch, cnt in ch_counts.items():
    pct   = cnt / total_mqls * 100
    rates = funnel_rates.get(ch, funnel_rates['other'])
    close = rates['sql_to_close'] * 100
    bar   = '#' * int(pct / 2)
    print(f"  {ch:<18} {cnt:>5,} MQLs ({pct:.1f}%)  {bar}  close rate: {close:.0f}%")

print("\n" + "-"*60)
print("MONTHLY MQL TREND")
print("-"*60)

monthly = df.groupby(['Year', 'Month', 'MonthName']).size().reset_index(name='MQLs')
monthly = monthly.sort_values(['Year', 'Month'])

prev = None
for _, row in monthly.iterrows():
    mqls = int(row['MQLs'])
    if prev:
        change = mqls - prev
        arrow  = '↑' if change > 0 else '↓'
        print(f"  {row['MonthName']:<12} {mqls:>5,}  {arrow} {abs(change):,}")
    else:
        print(f"  {row['MonthName']:<12} {mqls:>5,}")
    prev = mqls

print("\n" + "-"*60)
print("QUARTERLY BREAKDOWN")
print("-"*60)

qtr = df.groupby(['Year', 'Quarter']).size().reset_index(name='MQLs')
for _, row in qtr.iterrows():
    pct = row['MQLs'] / total_mqls * 100
    print(f"  Q{int(row['Quarter'])} {int(row['Year'])}  {int(row['MQLs']):>5,} MQLs  ({pct:.1f}% of total)")

print("\n" + "-"*60)
print("TOP LANDING PAGES")
print("-"*60)

top_pages = df.groupby('landing_page_id').size().reset_index(name='MQLs')\
              .sort_values('MQLs', ascending=False).head(10)

for i, (_, row) in enumerate(top_pages.iterrows(), 1):
    short = str(row['landing_page_id'])[:25] + '...'
    print(f"  {i:>2}. {short:<28} {int(row['MQLs']):>4,} MQLs")

print("\n" + "-"*60)
print("CHECK THESE AGAINST YOUR DASHBOARD")
print("-"*60)
print(f"""
  Total MQLs           : {total_mqls:,}
  Est. website visits  : {total_visits:,}
  Est. leads           : {total_leads:,}
  Est. SQLs            : {total_sqls:,}
  Est. closed deals    : {total_closed:,}
  End-to-end rate      : {e2e:.3f}%
  Top channel          : {ch_counts.index[0]} ({ch_counts.iloc[0]:,} MQLs)
  Best close rate      : referral (40%)
  Peak quarter         : Q1 2018 ({int(qtr[(qtr['Year']==2018)&(qtr['Quarter']==1)]['MQLs'].values[0]):,} MQLs)
  Unknown origin MQLs  : {int(ch_counts.get('unknown', 0)):,} ({ch_counts.get('unknown', 0)/total_mqls*100:.1f}%)
""")
