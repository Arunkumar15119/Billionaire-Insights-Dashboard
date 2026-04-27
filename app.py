import streamlit as st
import pandas as pd

# Page Config
st.set_page_config(page_title="Billionaire Dashboard",page_icon="💰",layout="wide")

# Title
st.title("💰 Billionaire Insights Dashboard")
st.write("Explore global billionaire data with simple interactive filters.")

# Load Data
@st.cache_data
def load_data():
    return pd.read_csv("Billionaires.csv")

try:
    df = load_data()
except:
    st.error("Dataset not found. Please check file path.")
    st.stop()

# 🔍 IMPORTANT: Adjust column names here
# Change these ONLY if needed after checking df.columns
NAME_COL = "personName"
WORTH_COL = "finalWorth"
COUNTRY_COL = "countryOfCitizenship"
INDUSTRY_COL = "source"
RANK_COL = "rank"

# Sidebar Filters
st.sidebar.header("🔍 Filters")

PersonName = st.sidebar.selectbox(
    "Select Person",
    ["All"]+sorted(df[NAME_COL].dropna().unique().tolist()))

Rank = st.sidebar.selectbox(
    "Select Rank",
    ["All"]+sorted(df[RANK_COL].dropna().unique().tolist()))

country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df[COUNTRY_COL].dropna().unique().tolist()))

industry = st.sidebar.selectbox(
    "Select Industry",
    ["All"] + sorted(df[INDUSTRY_COL].dropna().unique().tolist()))

# Apply Filters
filtered_df = df.copy()
st.image("Billionaire.png")
if PersonName!="All":
    filtered_df=filtered_df[filtered_df[NAME_COL]== PersonName]

if Rank != "All":
    filtered_df=filtered_df[filtered_df[RANK_COL]== Rank]

if country != "All":
    filtered_df = filtered_df[filtered_df[COUNTRY_COL] == country]

if industry != "All":
    filtered_df = filtered_df[filtered_df[INDUSTRY_COL] == industry]

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Billionaires", len(filtered_df))
col2.metric("Average Net Worth ($B)", round(filtered_df[WORTH_COL].mean(), 2))
col3.metric("Max Net Worth ($B)", filtered_df[WORTH_COL].max())

# Data
st.subheader("📊 Dataset")
st.dataframe(filtered_df, use_container_width=True)

# Chart
st.subheader("📈 Net Worth Distribution")
st.bar_chart(filtered_df.set_index(NAME_COL)[WORTH_COL])

# Top 10
st.subheader("🏆 Top 10 Billionaires")
top10 = filtered_df.sort_values(by=WORTH_COL, ascending=False).head(10)
st.dataframe(top10)

# Footer
st.markdown("---")
st.caption("Built with Streamlit | Beginner Data Analyst Project")