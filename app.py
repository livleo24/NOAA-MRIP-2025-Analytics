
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

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = ["#168C8C", "#12304A", "#62B6CB", "#7A9EBC", "#B8E4DF"]


# ============================================================
# 0. CUSTOM DASHBOARD THEME
# ============================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: #F5F8FC;
}
[data-testid="stHeader"] {
    background: rgba(245, 248, 252, 0.92);
}
.block-container {
    padding-top: 2.0rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E4EAF2;
}
section[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #12304A;
    font-weight: 750;
}
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #718096;
}
section[data-testid="stSidebar"] label {
    color: #28445D;
    font-weight: 600;
}

/* Selected multiselect chips: coordinated soft teal */
section[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: #DDF3F1 !important;
    background-color: #DDF3F1 !important;
    border: 1px solid #B8E4DF !important;
    border-radius: 7px !important;
    box-shadow: none !important;
}

/* Chip text and nested elements */
section[data-testid="stSidebar"] [data-baseweb="tag"],
section[data-testid="stSidebar"] [data-baseweb="tag"] * {
    color: #126B68 !important;
    -webkit-text-fill-color: #126B68 !important;
    font-weight: 600 !important;
}

/* Chip remove icon */
section[data-testid="stSidebar"] [data-baseweb="tag"] svg {
    fill: #168C8C !important;
    color: #168C8C !important;
}

/* Chip inner wrappers used by BaseWeb */
section[data-testid="stSidebar"] [data-baseweb="tag"] > div,
section[data-testid="stSidebar"] [data-baseweb="tag"] > span {
    background: #DDF3F1 !important;
    background-color: #DDF3F1 !important;
    border-radius: 7px !important;
}

/* Multiselect field */
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE5EF !important;
    border-radius: 9px !important;
}

/* Dropdown hover and selected option */
section[data-testid="stSidebar"] [role="option"]:hover,
section[data-testid="stSidebar"] [role="option"][aria-selected="true"] {
    background-color: #EAF7F6 !important;
    color: #126B68 !important;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E3EAF2;
    border-left: 4px solid #168C8C;
    border-radius: 13px;
    padding: 18px 20px;
    box-shadow: 0 3px 12px rgba(25, 55, 80, 0.045);
}
div[data-testid="stMetricLabel"] {
    color: #64788B;
    font-size: 0.88rem;
    font-weight: 600;
}
div[data-testid="stMetricValue"] {
    color: #12304A;
    font-weight: 800;
}
h1 {
    color: #12304A;
    letter-spacing: -0.8px;
    font-weight: 800 !important;
}
h2, h3 {
    color: #183B56;
    font-weight: 700 !important;
}
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #E5EBF2;
    border-radius: 14px;
    padding: 10px 10px 2px 10px;
    box-shadow: 0 3px 12px rgba(25, 55, 80, 0.035);
}
hr {
    border-color: #E1E8F0;
}
div[data-testid="stAlert"] {
    border-radius: 10px;
}
.dashboard-eyebrow {
    color: #168C8C;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 1.8px;
    text-transform: uppercase;
    margin-bottom: 0.25rem;
}
.dashboard-subtitle {
    color: #62788C;
    font-size: 1rem;
    line-height: 1.65;
}
.section-note {
    color: #718096;
    font-size: 0.88rem;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# 2. DATA DIRECTORY
# ============================================================

DATA_DIR = os.path.join("data", "processed")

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

        if not os.path.exists(path):
            raise FileNotFoundError(
                f"File not found: {path}"
            )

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
# 4. INTERACTIVE DASHBOARD FILTERS
# ============================================================

st.sidebar.markdown("## Dashboard Filters")
st.sidebar.caption("Refine the data displayed across the dashboard.")
st.sidebar.markdown("---")

# Work on a copy of the original dataset
filtered_df = integrated_df.copy()

# Preserve records with missing categorical values
filter_columns = ["AREA", "MONTH_TRIP", "COMMON", "MODE_F", "GEAR"]

for col in filter_columns:
    filtered_df[col] = filtered_df[col].fillna("Unknown / Missing")

# ------------------------------------------------------------
# 4.1 FISHING AREA FILTER
# ------------------------------------------------------------

area_options = sorted(
    filtered_df["AREA"].dropna().unique().tolist(),
    key=str
)

selected_areas = st.sidebar.multiselect(
    "Fishing Area",
    options=area_options,
    default=area_options,
    format_func=str,
    help="Select one or more fishing areas."
)

# ------------------------------------------------------------
# 4.2 MONTH FILTER
# ------------------------------------------------------------

month_names = {
    1: "January",
    2: "February",
    3: "March",
    4: "April",
    5: "May",
    6: "June",
    7: "July",
    8: "August",
    9: "September",
    10: "October",
    11: "November",
    12: "December"
}

month_options = sorted(
    filtered_df["MONTH_TRIP"].dropna().unique().tolist(),
    key=str
)

selected_months = st.sidebar.multiselect(
    "Month",
    options=month_options,
    default=month_options,
    format_func=lambda x: (
        month_names.get(int(x), str(x))
        if str(x).isdigit()
        else str(x)
    ),
    help="Select one or more months."
)

# ------------------------------------------------------------
# 4.3 FISH SPECIES FILTER
# ------------------------------------------------------------

species_options = sorted(
    filtered_df.loc[
        filtered_df["COMMON"].notna() &
        (
            filtered_df["COMMON"] !=
            "NO HARVEST / NO SPECIES RECORDED"
        ),
        "COMMON"
    ].unique().tolist()
)

selected_species = st.sidebar.multiselect(
    "Fish Species",
    options=species_options,
    default=species_options,
    help="Select one or more fish species."
)

# ------------------------------------------------------------
# 4.4 FISHING MODE FILTER
# ------------------------------------------------------------

mode_options = sorted(
    filtered_df["MODE_F"].dropna().unique().tolist(),
    key=str
)

selected_modes = st.sidebar.multiselect(
    "Fishing Mode",
    options=mode_options,
    default=mode_options,
    format_func=str,
    help="Select one or more fishing modes."
)

# ------------------------------------------------------------
# 4.5 FISHING GEAR FILTER
# ------------------------------------------------------------

gear_options = sorted(
    filtered_df["GEAR"].dropna().unique().tolist(),
    key=str
)

selected_gears = st.sidebar.multiselect(
    "Fishing Gear",
    options=gear_options,
    default=gear_options,
    format_func=str,
    help="Select one or more fishing gear categories."
)

# ------------------------------------------------------------
# 4.6 APPLY FILTERS
# ------------------------------------------------------------

filtered_df = filtered_df[
    filtered_df["AREA"].isin(selected_areas) &
    filtered_df["MONTH_TRIP"].isin(selected_months) &
    filtered_df["COMMON"].isin(selected_species) &
    filtered_df["MODE_F"].isin(selected_modes) &
    filtered_df["GEAR"].isin(selected_gears)
].copy()

st.sidebar.divider()

st.sidebar.metric(
    "Filtered Records",
    f"{len(filtered_df):,}"
)

st.sidebar.metric(
    "Selected Harvest",
    f"{filtered_df['HARVEST'].sum():,.0f}"
)

if len(filtered_df) == 0:
    st.warning(
        "No records match the selected filters. "
        "Please select different filter options."
    )
    st.stop()

# ============================================================
# 5. DASHBOARD HEADER
# ============================================================

st.markdown('<div class="dashboard-eyebrow">Marine Recreational Fisheries • 2025</div>', unsafe_allow_html=True)
st.title("NOAA MRIP 2025")
st.markdown(
    '<div class="dashboard-subtitle"><b>Recreational Fish Harvest Analytics</b><br>'
    'An interactive overview of harvest patterns, predictive model performance, '
    'and monitoring priorities using NOAA Marine Recreational Information Program data.</div>',
    unsafe_allow_html=True
)
st.caption("Use the filters in the sidebar to explore the dataset.")

st.divider()

# ============================================================
# 6. DASHBOARD OVERVIEW
# ============================================================

st.header("Dashboard Overview")
st.caption("A snapshot of harvest activity within the selected filters.")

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
    st.metric(
        "Total Records",
        f"{total_records:,}"
    )

with col2:
    st.metric(
        "Total Harvest",
        f"{total_harvest:,.0f}"
    )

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
# 7. DESCRIPTIVE ANALYTICS
# ============================================================

st.header("Descriptive Analytics")
st.caption("Explore which species, areas, and fishing activities contribute to observed harvest.")

# ------------------------------------------------------------
# 7.1 SPECIES HARVEST ANALYSIS
# ------------------------------------------------------------

st.subheader("Species Harvest Analysis")

species_plot = filtered_df[
    (filtered_df["HARVEST"] > 0) &
    (
        filtered_df["COMMON"] !=
        "NO HARVEST / NO SPECIES RECORDED"
    ) &
    filtered_df["COMMON"].notna()
].groupby("COMMON").agg(
    POSITIVE_RECORDS=("HARVEST", "count"),
    TOTAL_HARVEST=("HARVEST", "sum")
).reset_index()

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

fig_species.update_traces(
    textposition="outside"
)

fig_species.update_layout(
    yaxis_title="",
    xaxis_title="Total Harvest",
    height=430, margin=dict(l=20, r=35, t=65, b=45)
)

st.plotly_chart(
    fig_species,
    use_container_width=True
)

# ------------------------------------------------------------
# 7.2 GEOGRAPHIC HARVEST ANALYSIS
# ------------------------------------------------------------

st.subheader("Geographic Harvest Analysis")

area_plot = (
    filtered_df.groupby("AREA")
    .agg(TOTAL_HARVEST=("HARVEST", "sum"))
    .reset_index()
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

fig_area.update_traces(
    textposition="outside"
)

fig_area.update_layout(
    yaxis_title="",
    xaxis_title="Total Harvest",
    height=430, margin=dict(l=20, r=35, t=65, b=45)
)

st.plotly_chart(
    fig_area,
    use_container_width=True
)

st.divider()

# ============================================================
# 8. FISHING ACTIVITY ANALYSIS
# ============================================================

st.header("Fishing Activity Analysis")
st.caption("Compare harvest totals across fishing modes and gear categories.")

# ------------------------------------------------------------
# 8.1 FISHING MODE
# ------------------------------------------------------------

st.subheader("Harvest by Fishing Mode")

mode_plot = (
    filtered_df.groupby("MODE_F")
    .agg(TOTAL_HARVEST=("HARVEST", "sum"))
    .reset_index()
    .sort_values("TOTAL_HARVEST", ascending=False)
)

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

fig_mode.update_traces(
    textposition="outside"
)

fig_mode.update_layout(
    height=390, margin=dict(l=20, r=30, t=65, b=45)
)

st.plotly_chart(
    fig_mode,
    use_container_width=True
)

# ------------------------------------------------------------
# 8.2 FISHING GEAR
# ------------------------------------------------------------

st.subheader("Harvest by Fishing Gear")

gear_plot = (
    filtered_df.groupby("GEAR")
    .agg(TOTAL_HARVEST=("HARVEST", "sum"))
    .reset_index()
    .sort_values("TOTAL_HARVEST", ascending=False)
)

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

fig_gear.update_traces(
    textposition="outside"
)

fig_gear.update_layout(
    height=390, margin=dict(l=20, r=30, t=65, b=45)
)

st.plotly_chart(
    fig_gear,
    use_container_width=True
)

st.divider()

# ============================================================
# 9. TEMPORAL ANALYSIS
# ============================================================

st.header("Temporal Analysis")
st.caption("Review the distribution of harvest across the available months.")

st.subheader("Monthly Harvest Comparison")

monthly_plot = (
    filtered_df.groupby(
        ["YEAR_TRIP", "MONTH_TRIP"]
    )
    .agg(TOTAL_HARVEST=("HARVEST", "sum"))
    .reset_index()
)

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

fig_monthly.update_traces(
    textposition="outside"
)

fig_monthly.update_layout(
    height=390, margin=dict(l=20, r=30, t=65, b=45)
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

st.caption(
    "Source: NOAA Marine Recreational Information Program (MRIP), 2025."
)

st.divider()

# ============================================================
# 10. PREDICTIVE ANALYTICS
# ============================================================

st.header("Predictive Analytics")
st.caption("Evaluate model errors and identify the features contributing most to model predictions.")

# ------------------------------------------------------------
# 10.1 MODEL PERFORMANCE COMPARISON
# ------------------------------------------------------------

st.subheader("Model Performance Comparison")

performance_plot = model_performance.copy()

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

fig_mae.update_layout(
    height=360, margin=dict(l=20, r=30, t=65, b=45)
)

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

fig_rmse.update_layout(
    height=360, margin=dict(l=20, r=30, t=65, b=45)
)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        fig_mae,
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        fig_rmse,
        use_container_width=True
    )

fig_r2 = px.bar(
    performance_plot.sort_values(
        "R2 Score",
        ascending=False
    ),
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

fig_r2.update_layout(
    height=390, margin=dict(l=20, r=30, t=65, b=45)
)

st.plotly_chart(
    fig_r2,
    use_container_width=True
)

st.caption(
    "Lower MAE and RMSE indicate smaller prediction errors, "
    "while higher R-squared indicates better explanatory performance."
)

# ------------------------------------------------------------
# 10.2 FEATURE IMPORTANCE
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

st.info(
    "Predictive model performance is displayed using the "
    "original test-set evaluation results. "
    "The dashboard filters do not retrain the models."
)

st.divider()

# ============================================================
# 11. PRESCRIPTIVE ANALYTICS
# ============================================================

st.header("Prescriptive Analytics")
st.caption("Highlight observed harvest concentrations that may inform monitoring priorities.")

st.markdown("""
This section identifies fishing areas and species
that may require greater monitoring attention based
on observed harvest records.
""")

# ------------------------------------------------------------
# 11.1 HARVEST BY SPECIES AND AREA - HEATMAP
# ------------------------------------------------------------

st.subheader("Harvest Distribution by Species and Area")

prescriptive_df = filtered_df[
    (filtered_df["HARVEST"] > 0) &
    (
        filtered_df["COMMON"] !=
        "NO HARVEST / NO SPECIES RECORDED"
    ) &
    filtered_df["COMMON"].notna() &
    filtered_df["AREA"].notna()
].copy()

if not prescriptive_df.empty:

    top_10_species = (
        prescriptive_df.groupby("COMMON")["HARVEST"]
        .sum()
        .nlargest(10)
        .index
    )

    top_10_areas = (
        prescriptive_df.groupby("AREA")["HARVEST"]
        .sum()
        .nlargest(10)
        .index
    )

    heatmap_df = prescriptive_df[
        prescriptive_df["COMMON"].isin(top_10_species) &
        prescriptive_df["AREA"].isin(top_10_areas)
    ].copy()

    heatmap_df["AREA"] = heatmap_df["AREA"].astype(str)

    heatmap_data = heatmap_df.pivot_table(
        index="COMMON",
        columns="AREA",
        values="HARVEST",
        aggfunc="sum",
        fill_value=0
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
        text_auto=True,
        color_continuous_scale=[
            "#F1F8FA",
            "#DDF3F1",
            "#A8DCD6",
            "#62B6B0",
            "#168C8C",
            "#12304A"
        ]
    )

    fig_heatmap.update_layout(
        height=600,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#12304A", family="Inter, sans-serif"),
        coloraxis_colorbar=dict(
            title="Total Harvest",
            tickfont=dict(color="#62788C"),
            title_font=dict(color="#12304A")
        ),
        margin=dict(l=35, r=35, t=70, b=55)
    )

    st.plotly_chart(
        fig_heatmap,
        use_container_width=True
    )

    # --------------------------------------------------------
    # 11.2 HIGH PRIORITY FISHING AREAS
    # --------------------------------------------------------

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
        .sort_values(
            "TOTAL_HARVEST",
            ascending=False
        )
        .head(10)
        .copy()
    )

    priority_summary["AREA"] = (
        priority_summary["AREA"].astype(str)
    )

    fig_priority = px.bar(
        priority_summary.sort_values(
            "TOTAL_HARVEST",
            ascending=True
        ),
        x="TOTAL_HARVEST",
        y="AREA",
        orientation="h",
        title="Top Fishing Areas by Observed Harvest",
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

else:
    st.info(
        "No positive harvest records are available "
        "for the selected filters."
    )

st.caption(
    "Monitoring priorities are based on observed harvest records, "
    "not individual-level model predictions. "
    "Source: NOAA MRIP 2025."
)
