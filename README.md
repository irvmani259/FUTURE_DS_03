#  Marketing Funnel & Conversion Performance Analyzer

An interactive, Apple-inspired **Streamlit dashboard** for telemarketing campaign analytics — built to answer the core question every marketing team faces: *who converts, when, and why?*

---

##  Project Overview

This application analyses **bank telemarketing campaign data** (structured around the UCI Bank Marketing Dataset) to map the full customer journey from first contact through to subscription. It surfaces conversion patterns across demographics, call behaviour, timing, and economic conditions — all without any manual configuration.

Upload a CSV, or click **Try Sample Data** to generate 8,000 realistic synthetic records and explore the full dashboard immediately.

---

##  Features

###  Robust Data Ingestion
- Accepts CSV and TXT files with **auto-delimiter detection** (comma, semicolon, tab, pipe)
- Column name normalisation — strips quotes, whitespace, and casing inconsistencies
- Alias handling: `day` → `day_of_week`, `target`/`subscribed`/`deposit` → `y`
- Numeric coercion for all economic and campaign fields
- Filters dataset to valid `yes`/`no` target rows only

###  Built-in Sample Data Generator
- Generates 8,000 synthetic records with realistic conversion probabilities
- Probabilities are weighted by job type, month, call duration, previous outcome, economic indicators, and demographics
- Useful for exploration, testing, and demonstrations with no real data required

###  Six KPI Cards
Dynamically computed from the uploaded dataset:

| KPI | Description |
|-----|-------------|
| Contacts | Total outreach attempts |
| Subscribers | Count of successful conversions |
| Conversion Rate | Overall subscription percentage |
| Avg Call Duration | Overall vs. subscribers only |
| Contacts per Client | Average contact frequency |
| Non-Converted | Retargetable pool size |

###  Four Analytical Tabs

#### Tab 1 — Overview
- Subscription rate by month (sorted chronologically)
- Contact channel distribution (cellular vs. telephone) — pie chart
- Conversion by job category — top 10
- Call duration impact — bucketed from 0s to 600s+

#### Tab 2 — Funnel
- **Full conversion funnel**: Contacted → Engaged (30s+) → Interested (120s+) → Subscribed
- Previous campaign outcome impact (failure / nonexistent / success)
- Contact frequency decay — conversion rate vs. number of contacts (1–10)
- Education level correlation with subscription rate

#### Tab 3 — Segments
- Age group analysis (18–25, 25–35, 35–45, 45–55, 55–65, 65+)
- Marital status breakdown (pie)
- Housing loan status vs. conversion
- Top 12 converting segments table (across job, education, marital, housing, contact)
- Euribor rate band analysis (economic timing signal)
- Day-of-week conversion pattern (Mon–Fri)

#### Tab 4 — Insights
- **Six insight cards** with data-driven, auto-populated observations:
  - Highest-value job segment and its conversion rate
  - Best performing campaign month
  - Call duration signal (subscriber avg vs. overall avg)
  - Retargeting effectiveness from prior successes
  - Contact frequency sweet spot
  - Economic indicator timing
- **Key Recommendations** — five prioritised strategic actions
- **Quick Wins** — five immediate, this-month, and ongoing tactical steps

---

##  Tech Stack

| Layer | Library |
|-------|---------|
| UI Framework | `streamlit` |
| Data Processing | `pandas`, `numpy` |
| Visualisation | `plotly.express`, `plotly.graph_objects` |
| Typing & Structure | `dataclasses`, `typing` |
| Sample Data | Custom NumPy-based synthetic generator |

---

##  Project Structure

```
├── app.py        # Main Streamlit application (single-file)
└── README.md     # This file
```

---

##  Setup & Installation

### Prerequisites
- Python 3.8 or higher
- pip

### Install dependencies

```bash
pip install streamlit pandas numpy plotly openpyxl
```

### Run the app

```bash
python -m streamlit run app.py
```

The dashboard opens at `http://localhost:8501`.

---

##  Supported Datasets

The app is optimised for bank telemarketing datasets but accepts any CSV/TXT with a binary `y` (yes/no) target column.

| Dataset | Source |
|---------|--------|
| Bank Marketing Dataset | [UCI ML Repository](https://archive.ics.uci.edu/dataset/222/bank+marketing) |
| Google Analytics Revenue Prediction | [Kaggle](https://www.kaggle.com/competitions/ga-customer-revenue-prediction) |
| E-Commerce User Behaviour | [Kaggle](https://www.kaggle.com/datasets/mkechinov/ecommerce-behavior-data-from-multi-category-store) |
| Built-in synthetic sample | Click **Try Sample Data** in the sidebar |




---

##  How It Works

```
Upload CSV / TXT  (or use sample data)
        │
        ▼
Auto-detect delimiter → Normalise columns → Coerce types
        │
        ▼
Validate target column (y: yes / no)
        │
        ▼
Compute KPIs → Render 4 analytical tabs
        │
        ├── Overview    (month, channel, job, duration)
        ├── Funnel      (staged drop-off, outcomes, frequency, education)
        ├── Segments    (age, marital, housing, economic indicators, DOW)
        └── Insights    (auto-generated cards + recommendations)
```

---

##  Example Insights Generated

- "Students convert at 31% — prioritise this segment for maximum ROI"
- "March delivers 52% conversion — plan campaign peaks accordingly"
- "Subscribers average 320s vs 255s overall — longer conversations drive better outcomes"
- "Contacts beyond 5 attempts show significant conversion decay"
- "Low Euribor environments (0–1%) correlate with higher subscription rates"

---

##  Deliverable

This dashboard functions as a **client-ready funnel analysis report** that can be presented to:
- A marketing director reviewing campaign ROI
- A growth team optimising outreach strategy
- A sales operations team setting contact frequency policies

---

##  Skills Demonstrated

- Marketing funnel analysis (Contacted → Engaged → Interested → Converted)
- Conversion rate analysis across segments, timing, and channels
- KPI design and dynamic metric computation
- Business insight generation and recommendation writing
- Interactive dashboard development with Streamlit
- Synthetic data generation for reproducible demos
- Robust CSV parsing with multi-delimiter support

---

##  Notes

- The sample data generator produces statistically realistic conversion probabilities — suitable for portfolio demonstrations even without a real dataset
- All charts are fully interactive (hover, zoom, pan) via Plotly
- Segments with fewer than 5–10 records are automatically excluded to avoid misleading rates
- The app gracefully degrades when optional columns (e.g., `euribor3m`, `day_of_week`) are absent — those charts simply do not render

---

## Author

**[INAPAKURTHI RAJ VENKATA MANIKANTA]**
B.Tech — Data Science
Machine Learning Intern — Future Interns
LinkedIn: [Raj Venkata Manikanta Inapakurthi] | GitHub: [irvmani259]

------------------------------------------------