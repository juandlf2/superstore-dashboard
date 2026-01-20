# ------------------------------------------------------------
# import required libraries
# ------------------------------------------------------------
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ------------------------------------------------------------
# configure the Streamlit page layout
# ------------------------------------------------------------
st.set_page_config(
    page_title="Superstore Performance Dashboard",
    layout="wide"
)

# ------------------------------------------------------------
# load the dataset using Path.cwd() for portability
# ------------------------------------------------------------
BASE_DIR = Path.cwd()
data_path = BASE_DIR / "Superstore_Enriched.xlsx"
df = pd.read_excel(data_path)

# ensure date columns are parsed correctly
df["Order Date"] = pd.to_datetime(df["Order Date"])

# ------------------------------------------------------------
# dashboard title and description
# ------------------------------------------------------------
st.title("Superstore Performance Dashboard")
st.markdown(
    "Interactive dashboard using Plotly visuals. "
    "Explore sales, profit margin, and shipping performance."
)

# ============================================================
# sidebar Filters
# ============================================================

# ------------------------------------------------------------
# region filter
# ------------------------------------------------------------
regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

# ------------------------------------------------------------
# date range filter
# ------------------------------------------------------------
min_date = df["Order Date"].min()
max_date = df["Order Date"].max()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# ------------------------------------------------------------
# apply filters
# ------------------------------------------------------------
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Order Date"] >= pd.to_datetime(date_range[0])) &
    (df["Order Date"] <= pd.to_datetime(date_range[1]))
]

# ============================================================
# Visualization 1: Total Sales by Region (Plotly Bar Chart)
# ============================================================

# ------------------------------------------------------------
# Aggregate sales by region
# ------------------------------------------------------------
sales_by_region = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

st.subheader("Total Sales by Region")

fig_sales = px.bar(
    sales_by_region,
    x="Region",
    y="Sales",
    title="Total Sales by Region",
    labels={"Sales": "Total Sales"}
)

st.plotly_chart(fig_sales, use_container_width=True)

# ============================================================
# Visualization 2: Average Profit Margin by Regional Manager
# ============================================================

# ------------------------------------------------------------
# Calculate average profit margin by manager
# ------------------------------------------------------------
profit_by_manager = (
    filtered_df
    .groupby("Regional_Manager")["Profit_Margin"]
    .mean()
    .reset_index()
)

st.subheader("Average Profit Margin by Manager")

fig_profit = px.bar(
    profit_by_manager,
    x="Regional_Manager",
    y="Profit_Margin",
    title="Average Profit Margin by Manager",
    labels={"Profit_Margin": "Average Profit Margin"},
    color="Profit_Margin"
)

st.plotly_chart(fig_profit, use_container_width=True)

# ============================================================
# Visualization 3: Shipping Performance Breakdown (Plotly Pie Chart)
# ============================================================

# ------------------------------------------------------------
# Count orders by shipping performance
# ------------------------------------------------------------
# ------------------------------------------------------------
# Shipping Performance Breakdown (Pie Chart)
# ------------------------------------------------------------
ship_perf_counts = filtered_df["Ship_Performance"].value_counts().reset_index()
ship_perf_counts.columns = ["Ship_Performance", "Count"]

fig_ship = px.pie(
    ship_perf_counts,
    names="Ship_Performance",
    values="Count",
    title="Shipping Performance Distribution"
)

st.subheader("Shipping Performance Breakdown")
st.plotly_chart(fig_ship, use_container_width=True)


# ============================================================
# Data preview section
# ============================================================
st.subheader("📄 Filtered Data Preview")
st.dataframe(filtered_df.head(50))
