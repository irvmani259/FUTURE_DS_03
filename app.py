import io
import math
import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="Market Analytics",
    page_icon="https://cdn-icons-png.flaticon.com/128/3749/3749988.png",
    layout="wide",
)

# ============================================================================
# APPLE-INSPIRED THEME
# ============================================================================
# Color palette inspired by Apple Store
ACCENT = "#0071e3"  # Apple Blue
BG_PRIMARY = "#f5f5f7"  # Apple Light Gray
BG_SECONDARY = "#ffffff"  # White
TEXT_PRIMARY = "#1d1d1f"  # Apple Black
TEXT_SECONDARY = "#696969"  # Apple Gray
TEXT_TERTIARY = "#a1a1a6"  # Apple Light Gray
BORDER_COLOR = "#e5e5e7"  # Apple Border
SUCCESS = "#34c759"
DANGER = "#B284BE"
WARNING = "#ff9500"

st.markdown(
    f"""
    <style>
    * {{
        margin: 0;
        padding: 0;
    }}
    
    html, body, [data-testid="stAppViewContainer"] {{
        background-color: {BG_PRIMARY};
    }}
    
    .block-container {{
        max-width: 1280px;
        padding-top: 5rem;
        padding-bottom: 3rem;
        margin: 0 auto;
    }}
    
    /* Typography */
    h1, h2, h3 {{
        color: {TEXT_PRIMARY};
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        font-weight: 700;
        letter-spacing: -0.02em;
    }}
    
    h1 {{
        font-size: 3.5rem;
        line-height: 1.05;
        margin-bottom: 0.5rem;
    }}
    
    h2 {{
        font-size: 2rem;
        line-height: 1.1;
        margin-bottom: 1rem;
        margin-top: 1.5rem;
    }}
    
    h3 {{
        font-size: 1.3rem;
        margin-bottom: 0.75rem;
    }}
    
    body, p {{
        color: {TEXT_SECONDARY};
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        font-size: 1rem;
        line-height: 1.6;
    }}
    
    /* Hero Section */
    .hero {{
        background: linear-gradient(135deg, {BG_SECONDARY} 0%, #fafafa 100%);
        border-radius: 28px;
        padding: 4rem 3rem;
        text-align: center;
        margin-bottom: 3rem;
        border: 1px solid {BORDER_COLOR};
    }}
    
    .hero-eyebrow {{
        font-size: 0.85rem;
        font-weight: 600;
        color: {ACCENT};
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin-bottom: 1rem;
    }}
    
    .hero-title {{
        font-size: 3.5rem;
        font-weight: 800;
        line-height: 1.05;
        color: {TEXT_PRIMARY};
        margin-bottom: 1rem;
        letter-spacing: -0.01em;
    }}
    
    .hero-title span {{
        background: linear-gradient(135deg, {ACCENT}, #0050d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 2.7rem;
    }}
    
    .hero-subtitle {{
        font-size: 1rem;
        color: {TEXT_SECONDARY};
        max-width: 700px;
        margin: 0 auto;
        line-height: 1.23;
        font-family: "Lucida Console", "Courier New";
    }}
    
    /* Section Card */
    .section-card {{
        background: {BG_SECONDARY};
        border: 1px solid {BORDER_COLOR};
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }}
    
    /* KPI Cards Grid */
    .kpi-container {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-bottom: 2rem;
    }}
    
    .kpi-card {{
        background: {BG_SECONDARY};
        border: 1px solid {BORDER_COLOR};
        border-radius: 18px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.01);
        transition: all 0.3s ease;
    }}
    
    .kpi-card:hover {{
        border-color: #95CCDD;
        box-shadow: 0 4px 12px rgba(0, 113, 227, 0.08);
    }}
    
    .kpi-label {{
        font-size: 0.8rem;
        color: {TEXT_TERTIARY};
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }}
    
    .kpi-value {{
        font-size: 2.2rem;
        font-weight: 800;
        color: {TEXT_PRIMARY};
        margin-bottom: 0.3rem;
        letter-spacing: -0.01em;
    }}
    
    .kpi-delta {{
        font-size: 0.9rem;
        color: {TEXT_SECONDARY};
        font-weight: 500;
    }}
    
    .kpi-delta.positive {{
        color: {SUCCESS};
    }}
    
    .kpi-delta.negative {{
        color: {DANGER};
    }}
    
    /* Badge / Pill */
    .badge {{
        display: inline-block;
        padding: 0.35rem 0.75rem;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.02em;
        margin-bottom: 1rem;
    }}
    
    .badge-accent {{
        background: #f0f7ff;
        color: {ACCENT};
        border: 1px solid rgba(0, 113, 227, 0.15);
    }}
    
    .badge-success {{
        background: #f0fdf4;
        color: {SUCCESS};
        border: 1px solid rgba(52, 199, 89, 0.15);
    }}
    
    .badge-warning {{
        background: #fffbf0;
        color: {WARNING};
        border: 1px solid rgba(255, 149, 0, 0.15);
    }}
    
    .badge-danger {{
        background: #fff5f5;
        color: {DANGER};
        border: 1px solid rgba(255, 59, 48, 0.15);
    }}
    
    /* Insight Card */
    .insight-card {{
        background: {BG_SECONDARY};
        border: 1px solid {BORDER_COLOR};
        border-left: 3px solid {ACCENT};
        border-radius: 18px;
        padding: 1.5rem;
        height: 100%;
        transition: all 0.3s ease;
    }}
    
    .insight-card:hover {{
        border-left-color: #95CCDD;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
    }}
    
    .insight-icon-1 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;
        background-image: url('https://cdn-icons-png.flaticon.com/128/9795/9795329.png'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}
    .insight-icon-2 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;   
        background-image: url('https://cdn-icons-png.flaticon.com/128/7602/7602592.png'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}
    .insight-icon-3 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;
        background-image: url('https://cdn.prod.website-files.com/6365d860c7b7a7191055eb8a/69ab9be693a2c4053f4bd593_phone-call-01.svg'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}
    .insight-icon-4 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;
        background-image: url('https://cdn.prod.website-files.com/6365d860c7b7a7191055eb8a/69ab9bd7397c3c29fedf3a16_mark.svg'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}
    .insight-icon-5 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;
        background-image: url('https://cdn.prod.website-files.com/6365d860c7b7a7191055eb8a/69ab9bda9679120ba024c878_message-heart-square.svg'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}
    .insight-icon-6 {{
        font-size: 1.8rem;
        margin-bottom: 0.5rem;
        content: "";
        display: inline-block;
        width: 20px;
        height: 20px;
        background-image: url('https://cdn.prod.website-files.com/6365d860c7b7a7191055eb8a/69ab9b946845150adfd8eabd_clock-refresh.svg'); /* Insert address here */
        background-size: contain;
        background-repeat: no-repeat;
    }}

    .insight-title {{
        font-size: 1rem;
        font-weight: 700;
        color: {TEXT_PRIMARY};
        margin-bottom: 0.5rem;
    }}
    
    .insight-body {{
        font-size: 0.95rem;
        color: {TEXT_SECONDARY};
        line-height: 1.6;
    }}
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 2rem;
        border-bottom: 1px solid {BORDER_COLOR};
    }}
    
    .stTabs [data-baseweb="tab"] {{
        padding: 1rem 0;
        font-weight: 600;
        color: {TEXT_SECONDARY};
        font-style: sans-serif;
        border-bottom: 2px solid transparent;
    }}
    
    .stTabs [aria-selected="true"] [data-baseweb="tab"] {{
        color: {TEXT_PRIMARY};
        border-bottom-color: {ACCENT};
    }}
    
    /* Chart Container */
    .chart-container {{
        background: {BG_SECONDARY};
        border: 1px solid {BORDER_COLOR};
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        text-align: center;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.01);
    }}
    
    /* Separator */
    hr {{
        border: none;
        border-top: 1px solid {BORDER_COLOR};
        margin: 2rem 0;
    }}
    
    /* Data Table */
    .dataframe {{
        border-collapse: collapse;
        width: 100%;
        background: {BG_SECONDARY};
    }}
    
    .dataframe th {{
        background: {BG_PRIMARY};
        color: {TEXT_PRIMARY};
        font-weight: 600;
        padding: 1rem;
        border-bottom: 1px solid {BORDER_COLOR};
    }}
    
    .dataframe td {{
        padding: 1rem;
        border-bottom: 1px solid {BORDER_COLOR};
        color: {TEXT_SECONDARY};
    }}
    
    .dataframe tr:hover {{
        background: {BG_PRIMARY};
    }}
    
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background: {BG_SECONDARY};
        border-right: 1px solid {BORDER_COLOR};
    }}
    
    [data-testid="stSidebarContent"] {{
        padding: 1.5rem 1rem;
    }}
    
    /* Button Styling */
    .stButton > button {{
        width: 100%;
        padding: 0.75rem 1.5rem;
        background-color: #95CCDD;
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: 600;
        font-size: 0.95rem;
        cursor: pointer;
        transition: all 0.3s ease;
        letter-spacing: 0.01em;
    }}
    
    .stButton > button:hover {{
        background: #4274D9;
        box-shadow: 0 4px 12px rgba(0, 113, 227, 0.3);
    }}
    
    /* Info/Error Box */
    .stInfo, .stError, .stSuccess {{
        border-radius: 12px;
        border-left: 4px solid;
    }}
    
    .stInfo {{
        border-left-color: {ACCENT};
        background: #f0f7ff;
    }}
    
    .stError {{
        border-left-color: {DANGER};
        background: #fff5f5;
    }}
    
    .stSuccess {{
        border-left-color: {SUCCESS};
        background: #f0fdf4;
    }}
    
    /* Define the animation */
    @keyframes fadeDown {{
    0% {{
    opacity: 0;
    transform: translateY(-30px);
    }}
    100% {{
    opacity: 1;
    transform: translateY(0);
    }}
    }}

    /* Apply animation to major sections */
    .hero,
    .section-card,
    .kpi-card,
    .insight-card,
    .chart-container,
    .dataframe,
    .stInfo,
    .stError,
    .stSuccess,
    footer {{
    animation: fadeDown 1s ease forwards;
    }}

    /* Optional: staggered delays for nicer effect */
    .chart-container {{ animation-delay: 1s; }}
    .dataframe {{ animation-delay: 1s; }}
    .stInfo, .stError, .stSuccess {{ animation-delay: 1s; }}
    footer {{ animation-delay: 1s; }}

    @keyframes fadeDown {{
    0% {{
        opacity: 0;
        transform: translateY(-30px);
    }}
    100% {{
        opacity: 1;
        transform: translateY(0);
    }}
    }}

    /* Apply staggered animation to all element containers */
    .stElementContainer {{
    opacity: 0;
    animation: fadeDown 1s ease forwards;
    }}

    /* Footer */
    footer {{
        text-align: center;
        color: {TEXT_TERTIARY};
        font-size: 0.9rem;
        margin-top: 3rem;
        padding: 2rem 0;
        border-top: 1px solid {BORDER_COLOR};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ============================================================================
# DATA MODEL & HELPERS
# ============================================================================
REQUIRED_MIN_COLUMNS = {"y"}
BANK_FRIENDLY_COLUMNS = {
    "age", "job", "marital", "education", "default", "housing", "loan",
    "contact", "month", "day_of_week", "day", "duration", "campaign", "pdays",
    "previous", "poutcome", "emp.var.rate", "cons.price.idx", "cons.conf.idx",
    "euribor3m", "nr.employed", "y"
}

MONTH_ORDER = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
DOW_ORDER = ["mon", "tue", "wed", "thu", "fri"]

JOB_CONV = {
    "admin.": 0.12, "blue-collar": 0.07, "entrepreneur": 0.09, "housemaid": 0.10,
    "management": 0.14, "retired": 0.24, "self-employed": 0.11, "services": 0.09,
    "student": 0.31, "technician": 0.11, "unemployed": 0.14,
}

MONTH_CONV = {
    "jan": 0.22, "feb": 0.22, "mar": 0.52, "apr": 0.19, "may": 0.07, "jun": 0.13,
    "jul": 0.09, "aug": 0.09, "sep": 0.45, "oct": 0.49, "nov": 0.10, "dec": 0.45
}


def clean_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Clean column names."""
    df = df.copy()
    df.columns = [
        str(c).strip().replace('"', "").replace("'", "").lower()
        for c in df.columns
    ]
    return df


def clean_string_value(v):
    """Clean individual string values."""
    if pd.isna(v):
        return np.nan
    if isinstance(v, str):
        return v.strip().replace('"', "").replace("'", "")
    return v


def normalize_data(df: pd.DataFrame) -> pd.DataFrame:
    """FIX: Changed df.applymap to df.map for pandas 2.x compatibility."""
    df = clean_columns(df)
    df = df.map(clean_string_value)  # Fixed: applymap -> map

    # Alias handling
    if "day" in df.columns and "day_of_week" not in df.columns:
        df["day_of_week"] = df["day"]

    if "y" not in df.columns:
        for candidate in ["target", "subscribed", "deposit", "conversion", "response"]:
            if candidate in df.columns:
                df["y"] = df[candidate]
                break

    if "y" in df.columns:
        df["y"] = df["y"].astype(str).str.strip().str.lower()

    # Numeric coercion
    numeric_cols = [
        "age", "duration", "campaign", "pdays", "previous",
        "emp.var.rate", "cons.price.idx", "cons.conf.idx",
        "euribor3m", "nr.employed"
    ]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Lowercase category fields
    cat_cols = [
        "job", "marital", "education", "default", "housing", "loan",
        "contact", "month", "day_of_week", "poutcome"
    ]
    for col in cat_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.lower()

    # Keep only rows with valid target
    if "y" in df.columns:
        df = df[df["y"].isin(["yes", "no"])].copy()

    return df


def robust_read_csv(uploaded_file) -> pd.DataFrame:
    """Robustly read CSV with multiple delimiter support."""
    raw = uploaded_file.getvalue()

    for sep in [None, ";", ",", "\t", "|"]:
        try:
            if sep is None:
                df = pd.read_csv(io.BytesIO(raw), sep=None, engine="python")
            else:
                df = pd.read_csv(io.BytesIO(raw), sep=sep)
            df = clean_columns(df)
            if len(df.columns) > 1:
                return df
        except Exception:
            continue

    return pd.read_csv(io.BytesIO(raw))


def avg(series: pd.Series) -> float:
    """Calculate average safely."""
    s = pd.to_numeric(series, errors="coerce").dropna()
    return float(s.mean()) if not s.empty else 0.0


def conversion_rate(yes_count: int, total_count: int) -> float:
    """Calculate conversion rate percentage."""
    return (yes_count / total_count * 100) if total_count else 0.0


def group_conv_rate(df: pd.DataFrame, key: str, min_total: int = 10) -> pd.DataFrame:
    """Group conversion rates by category."""
    if key not in df.columns:
        return pd.DataFrame(columns=["label", "total", "yes", "rate"])

    tmp = df.copy()
    tmp[key] = tmp[key].fillna("unknown").astype(str)

    grouped = (
        tmp.groupby(key, dropna=False)
        .agg(
            total=("y", "count"),
            yes=("y", lambda s: (s == "yes").sum())
        )
        .reset_index()
        .rename(columns={key: "label"})
    )
    grouped["rate"] = np.where(grouped["total"] > 0, grouped["yes"] / grouped["total"] * 100, 0)
    grouped = grouped[grouped["total"] >= min_total].sort_values("rate", ascending=False).reset_index(drop=True)
    return grouped


def make_sample_data(n_rows: int = 8000, seed: int = 42) -> pd.DataFrame:
    """Generate realistic sample bank marketing data."""
    rng = np.random.default_rng(seed)

    jobs = ["admin.", "blue-collar", "entrepreneur", "housemaid", "management", "retired",
            "self-employed", "services", "student", "technician", "unemployed"]
    months = MONTH_ORDER
    days = DOW_ORDER
    marital = ["married", "single", "divorced"]
    education = ["basic.4y", "basic.6y", "basic.9y", "high.school", "professional.course", "university.degree"]
    poutcome = ["failure", "nonexistent", "success"]
    contacts = ["cellular", "telephone"]
    housing = ["yes", "no"]

    rows = []
    for _ in range(n_rows):
        job = rng.choice(jobs)
        month = rng.choice(months)
        pout = rng.choice(poutcome, p=[0.18, 0.72, 0.10])
        contact = rng.choice(contacts, p=[0.72, 0.28])
        age = int(rng.integers(18, 78))
        duration = int(rng.integers(30, 800))
        campaign = int(rng.integers(1, 11))
        edu = rng.choice(education)
        mar = rng.choice(marital, p=[0.55, 0.32, 0.13])
        hous = rng.choice(housing, p=[0.58, 0.42])
        euribor = round(float(rng.uniform(0.5, 4.8)), 3)
        empvar = round(float(rng.uniform(-1.8, 1.9)), 1)
        dow = rng.choice(days)

        # Conversion probability
        base = 0.08
        base += JOB_CONV.get(job, 0.11) * 0.25
        base += MONTH_CONV.get(month, 0.11) * 0.12

        if pout == "success":
            base += 0.18
        elif pout == "failure":
            base -= 0.02

        if contact == "cellular":
            base += 0.02

        if duration > 450:
            base += 0.18
        elif duration > 250:
            base += 0.08
        elif duration < 100:
            base -= 0.05

        if campaign > 5:
            base -= 0.04
        elif campaign <= 2:
            base += 0.01

        if age < 25 or age >= 60:
            base += 0.03

        if mar == "single":
            base += 0.015

        if hous == "no":
            base += 0.01

        if euribor < 1.5:
            base += 0.03
        elif euribor > 3.5:
            base -= 0.02

        prob = min(max(base, 0.01), 0.75)
        y = "yes" if rng.random() < prob else "no"

        rows.append({
            "age": age, "job": job, "marital": mar, "education": edu,
            "default": "no", "housing": hous, "loan": "no", "contact": contact,
            "month": month, "day_of_week": dow, "duration": duration,
            "campaign": campaign, "pdays": 999, "previous": 0, "poutcome": pout,
            "emp.var.rate": empvar, "cons.price.idx": 93.2, "cons.conf.idx": -36.0,
            "euribor3m": euribor, "nr.employed": 5100.0, "y": y,
        })

    return pd.DataFrame(rows)


def validate_dataset(df: pd.DataFrame) -> List[str]:
    """Validate dataset requirements."""
    issues = []
    if df.empty:
        issues.append("Dataset is empty.")
    if "y" not in df.columns:
        issues.append("Missing target column `y`.")
    else:
        y_vals = set(df["y"].dropna().astype(str).str.lower().unique())
        if not y_vals.intersection({"yes", "no"}):
            issues.append("Column `y` must contain yes/no values.")
    return issues


def best_label_from_group(grouped: pd.DataFrame) -> Tuple[str, float]:
    """Extract best label and rate from grouped data."""
    if grouped.empty:
        return "—", 0.0
    row = grouped.iloc[0]
    return str(row["label"]), float(row["rate"])


# ============================================================================
# SESSION STATE
# ============================================================================
if "df" not in st.session_state:
    st.session_state.df = None
if "dataset_name" not in st.session_state:
    st.session_state.dataset_name = None

# ============================================================================
# SIDEBAR
# ============================================================================
with st.sidebar:
    st.markdown("### ✦ Marketing Analytics Toolkit")
    st.markdown("---")
    st.markdown("### Upload Data")
    
    uploaded_file = st.file_uploader(
        "File must be in CSV or TXT format",
        type=["csv", "txt"],
        help=" marketing campaign data (CSV or TXT)"
    )

    if st.button("Try Sample Data", use_container_width=True):
        df = make_sample_data()
        df = normalize_data(df)
        st.session_state.df = df
        st.session_state.dataset_name = "Sample Dataset (8,000 records)"
        st.rerun()

    st.markdown("---")
    st.markdown("### About")
    st.markdown(
        "Optimized marketing data campaigns by identifying key conversion patterns to maximize customer acquisition and outreach efficiency."
    )

# ============================================================================
# LOAD & VALIDATE DATA
# ============================================================================
if uploaded_file is not None:
    try:
        df = robust_read_csv(uploaded_file)
        df = normalize_data(df)
        st.session_state.df = df
        st.session_state.dataset_name = uploaded_file.name
    except Exception as e:
        st.error(f"Could not parse file: {e}")

df = st.session_state.df
dataset_name = st.session_state.dataset_name

if df is None:
    st.markdown(
        f"""
        <div class="hero">
            <div class="hero-eyebrow">Marketing Analytics</div>
            <div class="hero-title">OPTIMIZE YOUR <span>DATA</span></div>
            <div class="hero-subtitle">
                Upload your telemarketing data to uncover conversion patterns,
                identify high-value segments, and boost subscription rates.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.info("Upload data in the sidebar or click **Try Sample Data** to begin.")
    st.stop()

issues = validate_dataset(df)
if issues:
    for issue in issues:
        st.error(issue)
    st.stop()

# ============================================================================
# METRICS CALCULATION
# ============================================================================
total = len(df)
subscribed_df = df[df["y"] == "yes"].copy()
n_sub = len(subscribed_df)
cr = conversion_rate(n_sub, total)
avg_dur = avg(df["duration"]) if "duration" in df.columns else 0.0
avg_dur_sub = avg(subscribed_df["duration"]) if "duration" in subscribed_df.columns else 0.0
avg_camp = avg(df["campaign"]) if "campaign" in df.columns else 0.0

# ============================================================================
# HERO SECTION
# ============================================================================
st.markdown(
    f"""
    <div class="hero">
        <div class="hero-eyebrow">Campaign Analysis</div>
        <div class="hero-title">MARKETING FUNNEL AND <br><span>CONVERSION PERFORMER</span></br></div>
        <div class="hero-subtitle">
            Data-driven insights from {total:,} outreach attempts
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================================================================
# KPI GRID
# ============================================================================
col1, col2, col3, col4, col5, col6 = st.columns(6)

kpis = [
    (col1, "Contacts", f"{total:,}", "Total outreach"),
    (col2, "Subscribers", f"{n_sub:,}", f"{cr:.1f}% conversion"),
    (col3, "Conversion", f"{cr:.2f}%", "Overall rate"),
    (col4, "Avg Duration", f"{round(avg_dur)}s", f"Subscribers: {round(avg_dur_sub)}s"),
    (col5, "Contacts/Client", f"{avg_camp:.1f}", "Average frequency"),
    (col6, "Non-Converted", f"{(total - n_sub):,}", "Retargetable"),
]

for col, label, value, delta in kpis:
    with col:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-delta">{delta}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ============================================================================
# TABS
# ============================================================================
tab1, tab2, tab3, tab4 = st.tabs(["Overview", "Funnel", "Segments", "Insights"])

# ============================================================================
# TAB 1: OVERVIEW
# ============================================================================
with tab1:
    col1, col2 = st.columns(2)

    with col1:
        month_group = group_conv_rate(df, "month", min_total=5)
        if not month_group.empty:
            month_group["month_order"] = month_group["label"].apply(lambda x: MONTH_ORDER.index(x) if x in MONTH_ORDER else 999)
            month_group = month_group.sort_values("month_order")
            best_month, best_month_rate = best_label_from_group(
                month_group.sort_values("rate", ascending=False).reset_index(drop=True)
            )

            fig = px.bar(
                month_group, x="label", y="rate",
                title="Subscription Rate by Month",
                labels={"label": "Month", "rate": "Conversion Rate (%)"},
                color="rate",
                color_continuous_scale=[[0, "#e8f0ff"], [1, ACCENT]],
            )
            fig.update_layout(title_x=0.3) 
            fig.update_layout(height=350, coloraxis_showscale=False, showlegend=False, hovermode="x unified")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(f'<span class="badge badge-success">Best: {best_month.title()} ({best_month_rate:.0f}%)</span>', unsafe_allow_html=True)

    with col2:
        contact_group = group_conv_rate(df, "contact", min_total=5)
        if not contact_group.empty:
            fig = px.pie(
                contact_group, names="label", values="total",
                title="Contacts by Channel",
                color="label",
                color_discrete_sequence=[ACCENT, SUCCESS],
            )
            fig.update_layout(title_x=0.3) 
            fig.update_layout(height=350, showlegend=True)
            st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:
        job_group = group_conv_rate(df, "job", min_total=10).head(10)
        if not job_group.empty:
            best_job, best_job_rate = best_label_from_group(job_group)
            fig = px.bar(
                job_group, x="label", y="rate",
                title="Conversion by Job Category",
                labels={"label": "Job", "rate": "Rate (%)"},
                color="rate",
                color_continuous_scale=[[0, "#e8f0ff"], [1, SUCCESS]],
            )
            fig.update_layout(title_x=0.33) 
            fig.update_layout(height=350, coloraxis_showscale=False, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(f'<span class="badge badge-success">Top: {best_job} ({best_job_rate:.0f}%)</span>', unsafe_allow_html=True)

    with col4:
        if "duration" in df.columns:
            buckets = [(0, 100, "0-100s"), (100, 200, "100-200s"), (200, 300, "200-300s"),
                       (300, 450, "300-450s"), (450, 600, "450-600s"), (600, 999999, "600s+")]
            dur_rows = []
            for lo, hi, label in buckets:
                subset = df[(df["duration"] >= lo) & (df["duration"] < hi)]
                dur_rows.append({"bucket": label, "rate": conversion_rate((subset["y"] == "yes").sum(), len(subset))})
            dur_df = pd.DataFrame(dur_rows)

            fig = px.bar(
                dur_df, x="bucket", y="rate",
                title="Call Duration Impact",
                labels={"bucket": "Duration", "rate": "Rate (%)"},
                color="rate",
                color_continuous_scale=[[0, "#e8f0ff"], [1, SUCCESS]],
            )
            fig.update_layout(title_x=0.34)
            fig.update_layout(height=350, coloraxis_showscale=False, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# TAB 2: FUNNEL
# ============================================================================
with tab2:
    st.markdown(f'<span class="badge badge-success">Overall CR: {cr:.1f}%</span>', unsafe_allow_html=True)

    contacted = len(df)
    engaged = len(df[df["duration"].fillna(0) >= 30]) if "duration" in df.columns else 0
    interested = len(df[df["duration"].fillna(0) >= 120]) if "duration" in df.columns else 0
    converted = n_sub

    funnel_df = pd.DataFrame({
        "Stage": ["Contacted", "Engaged (30s+)", "Interested (120s+)", "Subscribed"],
        "Count": [contacted, engaged, interested, converted],
    })

    fig_funnel = go.Figure(go.Funnel(
        y=funnel_df["Stage"], x=funnel_df["Count"],
        textinfo="value + percent initial",
        marker=dict(color=[ACCENT, "#5b9be6", "#2d7fb8", SUCCESS])
    ))
    fig_funnel.update_layout(height=450, showlegend=False, title_x=0.44)
    st.plotly_chart(fig_funnel, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        pout_group = group_conv_rate(df, "poutcome", min_total=5)
        if not pout_group.empty:
            fig = px.bar(
                pout_group, x="label", y="rate",
                title="Previous Campaign Impact",
                labels={"label": "Outcome", "rate": "Rate (%)"},
                color="label",
                color_discrete_sequence=[SUCCESS, ACCENT, DANGER],
            )
            fig.update_layout(height=350, showlegend=False, title_x=0.33)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        if "campaign" in df.columns:
            camp_rows = []
            for c in range(1, 11):
                subset = df[df["campaign"] == c]
                if len(subset) >= 5:
                    camp_rows.append({
                        "contacts": f"{c}",
                        "rate": conversion_rate((subset["y"] == "yes").sum(), len(subset)),
                    })
            camp_df = pd.DataFrame(camp_rows)
            if not camp_df.empty:
                fig = px.line(
                    camp_df, x="contacts", y="rate", markers=True,
                    title="Contact Frequency Decay",
                    labels={"contacts": "No. of Contacts", "rate": "Rate (%)"},
                )
                fig.update_traces(line=dict(color=ACCENT, width=3), marker=dict(size=8))
                fig.update_layout(height=350, title_x=0.33)
                st.plotly_chart(fig, use_container_width=True)

    edu_group = group_conv_rate(df, "education", min_total=20)
    if not edu_group.empty:
        fig = px.bar(
            edu_group.sort_values("rate", ascending=True), x="rate", y="label", orientation="h",
            title="Education Level Correlation",
            labels={"label": "Education", "rate": "Rate (%)"},
            color="rate",
            color_continuous_scale=[[0, ACCENT], [1, SUCCESS]],
        )
        fig.update_layout(height=400, coloraxis_showscale=False, title_x=0.39)
        st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# TAB 3: SEGMENTS
# ============================================================================
with tab3:
    col1, col2, col3 = st.columns(3)

    with col1:
        if "age" in df.columns:
            age_buckets = [(18, 25, "18-25"), (25, 35, "25-35"), (35, 45, "35-45"),
                           (45, 55, "45-55"), (55, 65, "55-65"), (65, 200, "65+")]
            age_rows = []
            for lo, hi, label in age_buckets:
                subset = df[(df["age"] >= lo) & (df["age"] < hi)]
                if len(subset) > 0:
                    age_rows.append({"age_group": label, "rate": conversion_rate((subset["y"] == "yes").sum(), len(subset))})
            age_df = pd.DataFrame(age_rows)

            fig = px.bar(
                age_df, x="age_group", y="rate",
                title="Age Segments",
                labels={"age_group": "Age", "rate": "Rate (%)"},
                color="rate",
                color_continuous_scale=[[0, ACCENT], [1, SUCCESS]],
            )
            fig.update_layout(height=300, coloraxis_showscale=False, showlegend=False, title_x=0.33)
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        marital_group = group_conv_rate(df, "marital", min_total=5)
        if not marital_group.empty:
            fig = px.pie(
                marital_group, names="label", values="total",
                title="Marital Status",
                color="label",
                color_discrete_sequence=[ACCENT, SUCCESS, WARNING],
            )
            fig.update_layout(height=300, title_x=0.33)
            st.plotly_chart(fig, use_container_width=True)

    with col3:
        housing_group = group_conv_rate(df, "housing", min_total=5)
        if not housing_group.empty:
            fig = px.bar(
                housing_group, x="label", y="rate",
                title="Housing Loan Status",
                labels={"label": "Status", "rate": "Rate (%)"},
                color="label",
                color_discrete_sequence=[ACCENT, SUCCESS],
            )
            fig.update_layout(title_x=0.33)
            fig.update_layout(height=300, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("### TOP CONVERTING SEGMENTS")
    seg_frames = []
    for key in ["job", "education", "marital", "housing", "contact"]:
        g = group_conv_rate(df, key, min_total=10)
        if not g.empty:
            g["category"] = key.title()
            seg_frames.append(g)

    if seg_frames:
        seg_df = pd.concat(seg_frames, ignore_index=True).sort_values("rate", ascending=False).head(12).copy()
        seg_df_display = seg_df[["label", "category", "total", "yes", "rate"]].copy()
        seg_df_display.columns = ["Segment", "Category", "Total", "Subscribed", "Rate (%)"]
        seg_df_display["Rate (%)"] = seg_df_display["Rate (%)"].apply(lambda x: f"{x:.1f}%")
        st.dataframe(seg_df_display, use_container_width=True, hide_index=True)

    col4, col5 = st.columns(2)

    with col4:
        if "euribor3m" in df.columns and df["euribor3m"].notna().sum() > 0:
            eur_buckets = [(0, 1, "0-1%"), (1, 2, "1-2%"), (2, 3, "2-3%"), (3, 4, "3-4%"), (4, 10, "4%+")]
            eur_rows = []
            for lo, hi, label in eur_buckets:
                subset = df[(df["euribor3m"] >= lo) & (df["euribor3m"] < hi)]
                if len(subset) > 10:
                    eur_rows.append({"bucket": label, "rate": conversion_rate((subset["y"] == "yes").sum(), len(subset))})
            eur_df = pd.DataFrame(eur_rows)
            if not eur_df.empty:
                fig = px.line(
                    eur_df, x="bucket", y="rate", markers=True,
                    title="Economic Conditions",
                    labels={"bucket": "Euribor Rate", "rate": "Rate (%)"},
                )
                fig.update_traces(line=dict(color="#bf5af2", width=3), marker=dict(size=8))
                fig.update_layout(height=300, title_x=0.33)
                st.plotly_chart(fig, use_container_width=True)

    with col5:
        dow_col = "day_of_week" if "day_of_week" in df.columns else "day" if "day" in df.columns else None
        if dow_col:
            dow_rows = []
            for d in DOW_ORDER:
                subset = df[df[dow_col] == d]
                if len(subset) > 0:
                    dow_rows.append({"day": d.title(), "rate": conversion_rate((subset["y"] == "yes").sum(), len(subset))})
            dow_df = pd.DataFrame(dow_rows)
            if not dow_df.empty:
                fig = px.bar(
                    dow_df, x="day", y="rate",
                    title="Day of Week",
                    labels={"day": "Day", "rate": "Rate (%)"},
                    color="rate",
                    color_continuous_scale=[[0, ACCENT], [1, SUCCESS]],
                )
                fig.update_layout(height=300, coloraxis_showscale=False, showlegend=False, title_x=0.33)
                st.plotly_chart(fig, use_container_width=True)

# ============================================================================
# TAB 4: INSIGHTS
# ============================================================================
with tab4:
    st.markdown(
        f"""
        <div class="section-card" style="background: linear-gradient(135deg, {ACCENT}, #D0E7E6); color: white; border: none;">
            <div style="font-size: 0.9rem; font-weight: 600; opacity: 0.9; margin-bottom: 0.5rem;">SMART INSIGHTS</div>
            <div style="font-size: 2rem; font-weight: 800; margin-bottom: 0.5rem;">Data-Driven Recommendations</div>
            <div style="font-size: 1rem; opacity: 0.95;">Actionable strategies based on your campaign data</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Key metrics for insights
    job_group = group_conv_rate(df, "job", min_total=10)
    month_group = group_conv_rate(df, "month", min_total=5)
    pout_group = group_conv_rate(df, "poutcome", min_total=5)

    best_job, best_job_rate = best_label_from_group(job_group)
    best_month, best_month_rate = best_label_from_group(
        month_group.sort_values("rate", ascending=False).reset_index(drop=True) if not month_group.empty else month_group
    )

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)
    col5, col6 = st.columns(2)

    with col1:
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-1"></div>
                <div class="insight-title">Highest-Value Segment</div>
                <div class="insight-body">
                    <strong>{best_job if best_job != '—' else 'N/A'}</strong> converts at <strong>{best_job_rate:.1f}%</strong>.
                    Prioritize this segment for maximum ROI.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-2"></div>
                <div class="insight-title">Best Calling Month</div>
                <div class="insight-body">
                    <strong>{best_month.title() if best_month != '—' else 'N/A'}</strong> delivers <strong>{best_month_rate:.1f}%</strong> conversion.
                    Plan campaign peaks accordingly.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-3"></div>
                <div class="insight-title">Call Duration Matters</div>
                <div class="insight-body">
                    Subscribers average <strong>{round(avg_dur_sub)}s</strong> vs <strong>{round(avg_dur)}s</strong> overall.
                    Longer conversations drive better outcomes.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        p_succ = None
        if not pout_group.empty and "success" in pout_group["label"].values:
            p_succ = float(pout_group[pout_group["label"] == "success"]["rate"].iloc[0])
        
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-4"></div>
                <div class="insight-title">Retargeting Works</div>
                <div class="insight-body">
                    Prior successful contacts convert significantly better.
                    Build retargeting lists from past winners.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col5:
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-5"></div>
                <div class="insight-title">Contact Sweet Spot</div>
                <div class="insight-body">
                    Multiple contacts reduce conversion rates.
                    Focus on quality over quantity in outreach frequency.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col6:
        st.markdown(
            f"""
            <div class="insight-card">
                <div class="insight-icon-6"></div>
                <div class="insight-title">Economic Timing</div>
                <div class="insight-body">
                    Macro indicators influence campaign performance.
                    Time campaigns around favorable economic windows.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("---")

    col_rec1, col_rec2 = st.columns(2)

    with col_rec1:
        st.markdown("### KEY RECOMMENDATIONS")
        st.markdown(
            f"""
            1. **Segment First** — Prioritize high-conversion segments like {best_job} over broad outreach
            2. **Quality Calls** — Focus on extending conversations beyond 2 minutes
            3. **Reduce Frequency** — Limit repeated contacts to avoid conversion decay
            4. **Time Campaigns** — Peak in {best_month.title()} and high-performing weekdays
            5. **Retarget Winners** — Re-engage prior successful contacts first
            """
        )

    with col_rec2:
        st.markdown("### QUICK WINS")
        st.markdown(
            f"""
            - **Immediate**: Focus next campaign on {best_job} segment
            - **This Month**: Schedule calls on high-performing days
            - **Q-Planning**: Reserve budget for {best_month.title()} campaign push
            - **Ongoing**: Track average call duration per agent weekly
            - **Analysis**: Monitor conversion by contact channel bi-weekly
            """
        )

# ============================================================================
# FOOTER
# ============================================================================
st.markdown("---")
st.caption(
    "Marketing Analytics · Classy Design · "
    "Sample Dataset - UCI Bank Marketing · Built with Streamlit"
)