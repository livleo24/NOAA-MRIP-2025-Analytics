# NOAA MRIP 2025 – Recreational Fish Harvest Analytics

**Enterprise Analytics Final Project**

An end-to-end analytics project using NOAA Marine Recreational Information Program (MRIP) 2025 data to analyze recreational fishing harvest patterns, evaluate predictive models, and identify potential fisheries monitoring priorities.

## 1. Project Overview

This project analyzes recreational fishing harvest data from NOAA MRIP 2025. It applies descriptive, predictive, and prescriptive analytics to explore harvest patterns and support data-driven fisheries monitoring.

**Organization:** NOAA Fisheries – Marine Recreational Information Program (MRIP)

**Business Problem:** Understanding recreational fish harvest patterns and developing data-driven insights to support fisheries resource monitoring.

## 2. Project Objectives

- Identify fish species with the highest recorded harvest quantities.
- Analyze harvest distribution across fishing areas, modes, and gear categories.
- Evaluate machine learning models for predicting harvest quantities.
- Identify fishing areas and species with high observed harvest for potential monitoring priorities.
- Present analytical findings through an interactive dashboard.

## 3. Dataset

This project uses the original **NOAA MRIP 2025** dataset.

The raw dataset consists of 18 CSV files organized into three data categories:

- **Catch-level data:** Information about fish species, harvest quantities, and catch records.
- **Trip-level data:** Information about recreational fishing trips and trip characteristics.
- **Size-level data:** Information about fish size measurements.

### Data Directory Structure

```text
data/
├── raw/
│   └── Original NOAA MRIP 2025 CSV files (18 files)
│
└── processed/
    ├── integrated_data.csv
    ├── overall_summary.csv
    ├── species_summary.csv
    ├── area_summary.csv
    ├── mode_summary.csv
    ├── gear_summary.csv
    ├── monthly_summary.csv
    ├── model_performance.csv
    └── feature_importance.csv
```

The raw data is retained in its original form, while the processed datasets are used for analysis, modeling, and dashboard development.

**Data Source:** NOAA Fisheries – Marine Recreational Information Program (MRIP).

## 4. Analytics Approach

### Descriptive Analytics
Examines harvest patterns by fish species, fishing area, fishing mode, fishing gear, and month.

### Predictive Analytics
Evaluates machine learning models to estimate recreational fish harvest quantities and compares their performance using MAE, RMSE, and R-squared.

### Prescriptive Analytics
Highlights areas and species with high observed harvest concentrations to support potential fisheries monitoring priorities.

## 5. Interactive Dashboard

The project includes an interactive dashboard developed using Streamlit and Plotly.

Dashboard sections:
- Dashboard Overview
- Descriptive Analytics
- Predictive Analytics
- Prescriptive Analytics

## 6. Repository Structure

```text
NOAA-MRIP-2025-Analytics/
├── data/
│   ├── raw/
│   └── processed/
├── dashboard/
├── notebook/
├── pipeline/
├── report/
├── app.py
├── requirements.txt
└── README.md
```

## 7. Tools and Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit
- Google Colab
- GitHub

## 8. Project Status

The project includes data preprocessing, descriptive analysis, predictive model evaluation, prescriptive analysis, and an interactive dashboard.

