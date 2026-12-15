
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import os

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NOAA MRIP 2025 Dashboard",
    page_icon="🐟",
    layout="wide"
)

# ============================================================
# 2. DATA DIRECTORY
# ============================================================

DATA_DIR = (
    "data"
)

# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    filenames = {
        "integrated": "integrated_data.csv",
        "overall": "overall_summary.csv",
        "species": "species_summary.csv",
        "area": "area_summary.csv",
        "mode": "mode_summary.csv",
        "gear": "gear_summary.csv",
        "monthly": "monthly_summary.csv",
        "model": "model_performance.csv",
        "importance": "feature_importance.csv"
    }

    data = {}

    for key, filename in filenames.items():
        path = os.path.join(DATA_DIR, filename)
        data[key] = pd.read_csv(path)

    return data


data = load_data()

integrated_df = data["integrated"]
overall_summary = data["overall"]
species_summary = data["species"]
area_summary = data["area"]
mode_summary = data["mode"]
gear_summary = data["gear"]
monthly_summary = data["monthly"]
model_performance = data["model"]
feature_importance = data["importance"]

# ============================================================
# 4. DASHBOARD HEADER
# ============================================================

st.title("NOAA MRIP 2025")
st.subheader("Recreational Fish Harvest Analytics Dashboard")

st.markdown("""
An interactive dashboard presenting descriptive,
predictive, and prescriptive analytics based on
NOAA Marine Recreational Information Program data.
""")

st.divider()

# ============================================================
# 5. DASHBOARD OVERVIEW
# ============================================================

st.header("Dashboard Overview")

total_records = len(integrated_df)
total_harvest = integrated_df["HARVEST"].sum()

positive_harvest_records = (
    integrated_df["HARVEST"] > 0
).sum()

positive_harvest_rate = (
    positive_harvest_records / total_records
) * 100

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Records", f"{total_records:,}")

with col2:
    st.metric("Total Harvest", f"{total_harvest:,}")

with col3:
    st.metric(
        "Positive Harvest Records",
        f"{positive_harvest_records:,}"
    )

with col4:
    st.metric(
        "Positive Harvest Rate",
        f"{positive_harvest_rate:.2f}%"
    )

st.divider()

# ============================================================
# 6. DESCRIPTIVE ANALYTICS
# ============================================================

st.header("Descriptive Analytics")

# ------------------------------------------------------------
# 6.1 SPECIES HARVEST ANALYSIS
# ------------------------------------------------------------

st.subheader("Species Harvest Analysis")

species_plot = species_summary.copy()

species_plot = species_plot[
    (species_plot["POSITIVE_RECORDS"] > 0) &
    (species_plot["COMMON"] != "NO HARVEST / NO SPECIES RECORDED")
]

top_species = (
    species_plot
    .sort_values("TOTAL_HARVEST", ascending=False)
    .head(10)
    .sort_values("TOTAL_HARVEST", ascending=True)
)

fig_species = px.bar(
    top_species,
    x="TOTAL_HARVEST",
    y="COMMON",
    orientation="h",
    title="Top 10 Species by Total Harvest",
    labels={
        "TOTAL_HARVEST": "Total Harvest",
        "COMMON": "Fish Species"
    },
    text="TOTAL_HARVEST"
)

fig_species.update_traces(textposition="outside")
fig_species.update_layout(
    yaxis_title="",
    xaxis_title="Total Harvest",
    height=500
)

st.plotly_chart(fig_species, use_container_width=True)

# ------------------------------------------------------------
# 6.2 GEOGRAPHIC HARVEST ANALYSIS
# ------------------------------------------------------------

st.subheader("Geographic Harvest Analysis")

area_plot = (
    area_summary
    .sort_values("TOTAL_HARVEST", ascending=False)
    .head(10)
    .copy()
)

area_plot["AREA"] = area_plot["AREA"].astype(str)

area_plot = area_plot.sort_values(
    "TOTAL_HARVEST",
    ascending=True
)

fig_area = px.bar(
    area_plot,
    x="TOTAL_HARVEST",
    y="AREA",
    orientation="h",
    title="Top 10 Fishing Areas by Total Harvest",
    labels={
        "TOTAL_HARVEST": "Total Harvest",
        "AREA": "Fishing Area"
    },
    text="TOTAL_HARVEST"
)

fig_area.update_traces(textposition="outside")
fig_area.update_layout(
    yaxis_title="",
    xaxis_title="Total Harvest",
    height=500
)

st.plotly_chart(fig_area, use_container_width=True)

st.divider()

# ============================================================
# 7. FISHING ACTIVITY ANALYSIS
# ============================================================

st.header("Fishing Activity Analysis")

# ------------------------------------------------------------
# 7.1 FISHING MODE
# ------------------------------------------------------------

st.subheader("Harvest by Fishing Mode")

mode_plot = mode_summary.sort_values(
    "TOTAL_HARVEST",
    ascending=False
).copy()

mode_plot["MODE_F"] = mode_plot["MODE_F"].astype(str)

fig_mode = px.bar(
    mode_plot,
    x="MODE_F",
    y="TOTAL_HARVEST",
    title="Total Harvest by Fishing Mode",
    labels={
        "MODE_F": "Fishing Mode Code",
        "TOTAL_HARVEST": "Total Harvest"
    },
    text="TOTAL_HARVEST"
)

fig_mode.update_traces(textposition="outside")
fig_mode.update_layout(height=450)

st.plotly_chart(fig_mode, use_container_width=True)

# ------------------------------------------------------------
# 7.2 FISHING GEAR
# ------------------------------------------------------------

st.subheader("Harvest by Fishing Gear")

gear_plot = gear_summary.sort_values(
    "TOTAL_HARVEST",
    ascending=False
).copy()

gear_plot["GEAR"] = gear_plot["GEAR"].astype(str)

fig_gear = px.bar(
    gear_plot,
    x="GEAR",
    y="TOTAL_HARVEST",
    title="Total Harvest by Fishing Gear",
    labels={
        "GEAR": "Fishing Gear Code",
        "TOTAL_HARVEST": "Total Harvest"
    },
    text="TOTAL_HARVEST"
)

fig_gear.update_traces(textposition="outside")
fig_gear.update_layout(height=450)

st.plotly_chart(fig_gear, use_container_width=True)

st.divider()

# ============================================================
# 8. TEMPORAL ANALYSIS
# ============================================================

st.header("Temporal Analysis")

st.subheader("Monthly Harvest Comparison")

monthly_plot = monthly_summary.copy()

month_names = {
    11: "November",
    12: "December"
}

monthly_plot["MONTH_NAME"] = (
    monthly_plot["MONTH_TRIP"]
    .map(month_names)
    .fillna(monthly_plot["MONTH_TRIP"].astype(str))
)

monthly_plot = monthly_plot.sort_values("MONTH_TRIP")

fig_monthly = px.bar(
    monthly_plot,
    x="MONTH_NAME",
    y="TOTAL_HARVEST",
    title="Total Harvest by Month",
    labels={
        "MONTH_NAME": "Month",
        "TOTAL_HARVEST": "Total Harvest"
    },
    text="TOTAL_HARVEST"
)

fig_monthly.update_traces(textposition="outside")
fig_monthly.update_layout(height=450)

st.plotly_chart(fig_monthly, use_container_width=True)

st.caption(
    "Source: NOAA Marine Recreational Information Program (MRIP), 2025."
)


# ============================================================
# 9. PREDICTIVE ANALYTICS
# ============================================================

st.divider()

st.header("Predictive Analytics")

# ------------------------------------------------------------
# 9.1 MODEL PERFORMANCE COMPARISON
# ------------------------------------------------------------

st.subheader("Model Performance Comparison")

performance_plot = model_performance.copy()

# MAE comparison
fig_mae = px.bar(
    performance_plot.sort_values("MAE", ascending=True),
    x="MAE",
    y="Model",
    orientation="h",
    title="Mean Absolute Error (MAE) by Model",
    labels={
        "MAE": "Mean Absolute Error",
        "Model": "Model"
    },
    text="MAE"
)

fig_mae.update_traces(
    texttemplate="%{x:.4f}",
    textposition="outside"
)

fig_mae.update_layout(height=400)

# RMSE comparison
fig_rmse = px.bar(
    performance_plot.sort_values("RMSE", ascending=True),
    x="RMSE",
    y="Model",
    orientation="h",
    title="Root Mean Squared Error (RMSE) by Model",
    labels={
        "RMSE": "Root Mean Squared Error",
        "Model": "Model"
    },
    text="RMSE"
)

fig_rmse.update_traces(
    texttemplate="%{x:.4f}",
    textposition="outside"
)

fig_rmse.update_layout(height=400)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(fig_mae, use_container_width=True)

with col2:
    st.plotly_chart(fig_rmse, use_container_width=True)

# R2 comparison
fig_r2 = px.bar(
    performance_plot.sort_values("R2 Score", ascending=False),
    x="Model",
    y="R2 Score",
    title="R-squared Score by Model",
    labels={
        "Model": "Model",
        "R2 Score": "R-squared Score"
    },
    text="R2 Score"
)

fig_r2.update_traces(
    texttemplate="%{y:.4f}",
    textposition="outside"
)

fig_r2.update_layout(height=450)

st.plotly_chart(fig_r2, use_container_width=True)

st.caption(
    "Lower MAE and RMSE indicate smaller prediction errors, "
    "while higher R-squared indicates better explanatory performance."
)

# ------------------------------------------------------------
# 9.2 FEATURE IMPORTANCE
# ------------------------------------------------------------

st.subheader("Feature Importance")

importance_plot = (
    feature_importance
    .sort_values("Importance", ascending=False)
    .head(15)
    .sort_values("Importance", ascending=True)
    .copy()
)

fig_importance = px.bar(
    importance_plot,
    x="Importance",
    y="Feature",
    orientation="h",
    title="Top 15 Features by Importance",
    labels={
        "Importance": "Feature Importance",
        "Feature": "Feature"
    },
    text="Importance"
)

fig_importance.update_traces(
    texttemplate="%{x:.4f}",
    textposition="outside"
)

fig_importance.update_layout(
    height=600,
    yaxis_title="",
    xaxis_title="Feature Importance"
)

st.plotly_chart(
    fig_importance,
    use_container_width=True
)

st.caption(
    "Feature importance represents the relative contribution "
    "of each feature to the fitted model."
)


# ============================================================
# 10. PRESCRIPTIVE ANALYTICS
# ============================================================

st.divider()

st.header("Prescriptive Analytics")

st.markdown("""
This section identifies fishing areas and species
that may require greater monitoring attention based
on observed harvest records.
""")

# ------------------------------------------------------------
# 10.1 HARVEST BY SPECIES AND AREA - HEATMAP
# ------------------------------------------------------------

st.subheader("Harvest Distribution by Species and Area")

prescriptive_df = integrated_df.copy()

st.write("Unique fishing areas:", integrated_df["AREA"].nunique())

st.write(
    "Available fishing areas:",
    sorted(integrated_df["AREA"].dropna().astype(str).unique())
)

# Exclude records without a recorded species
prescriptive_df = prescriptive_df[

# Exclude records without a recorded species
prescriptive_df = prescriptive_df[
    (prescriptive_df["HARVEST"] > 0) &
    (prescriptive_df["COMMON"] != "NO HARVEST / NO SPECIES RECORDED") &
    (prescriptive_df["COMMON"].notna()) &
    (prescriptive_df["AREA"].notna())
].copy()

# Select top 10 species by observed harvest
top_10_species = (
    prescriptive_df.groupby("COMMON")["HARVEST"]
    .sum()
    .nlargest(10)
    .index
)

# Select top 10 areas by observed harvest
top_10_areas = (
    prescriptive_df.groupby("AREA")["HARVEST"]
    .sum()
    .nlargest(10)
    .index
)

heatmap_df = prescriptive_df[
    prescriptive_df["COMMON"].isin(top_10_species) &
    prescriptive_df["AREA"].isin(top_10_areas)
]

# Aggregate harvest by species and area
heatmap_df["AREA"] = heatmap_df["AREA"].astype(str)

heatmap_data = heatmap_df.pivot_table(
    index="COMMON",
    columns="AREA",
    values="HARVEST",
    aggfunc="sum",
    fill_value=0
)

heatmap_data = heatmap_data.reindex(
    index=top_10_species
)

fig_heatmap = px.imshow(
    heatmap_data,
    labels={
        "x": "Fishing Area",
        "y": "Fish Species",
        "color": "Total Harvest"
    },
    title="Top 10 Species and Fishing Areas by Observed Harvest",
    aspect="auto",
    text_auto=True
)

fig_heatmap.update_layout(height=600)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)

# ------------------------------------------------------------
# 10.2 HIGH PRIORITY FISHING AREAS
# ------------------------------------------------------------

st.subheader("High Priority Fishing Areas")

priority_summary = (
    prescriptive_df.groupby("AREA")
    .agg(
        TOTAL_HARVEST=("HARVEST", "sum"),
        POSITIVE_RECORDS=("HARVEST", "count"),
        MEAN_HARVEST=("HARVEST", "mean")
    )
    .reset_index()
)

priority_summary = (
    priority_summary
    .sort_values("TOTAL_HARVEST", ascending=False)
    .head(10)
    .copy()
)

priority_summary["AREA"] = (
    priority_summary["AREA"].astype(str)
)

st.write(
    "Areas in priority summary:",
    len(priority_summary)
)

fig_priority = px.bar(
    priority_summary.sort_values(
        "TOTAL_HARVEST",
        ascending=True
    ),
    x="TOTAL_HARVEST",
    y="AREA",
    orientation="h",
    title="Top 10 Fishing Areas by Observed Harvest",
    labels={
        "TOTAL_HARVEST": "Total Observed Harvest",
        "AREA": "Fishing Area"
    },
    text="TOTAL_HARVEST"
)

fig_priority.update_traces(
    textposition="outside"
)

fig_priority.update_layout(
    height=500,
    yaxis_title="",
    xaxis_title="Total Observed Harvest"
)

st.plotly_chart(
    fig_priority,
    use_container_width=True
)

st.caption(
    "Monitoring priorities are based on observed harvest records, "
    "not individual-level model predictions. "
    "Source: NOAA MRIP 2025."
)
