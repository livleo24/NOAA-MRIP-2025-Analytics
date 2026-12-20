# NOAA MRIP 2025 – Recreational Fish Harvest Analytics

**Enterprise Analytics Final Project**

An end-to-end analytics project using the NOAA Marine Recreational Information Program (MRIP) 2025 dataset to analyze recreational fishing harvest patterns, evaluate predictive models, and identify potential fisheries monitoring priorities.

## 1. Project Overview

This project analyzes recreational fishing harvest data from NOAA MRIP 2025 using descriptive, predictive, and prescriptive analytics. The analysis aims to identify harvest patterns, evaluate the performance of machine learning models, and provide data-driven insights to support fisheries monitoring.

**Organization:** NOAA Fisheries – Marine Recreational Information Program (MRIP)

**Business Problem:** Understanding recreational fish harvest patterns and developing data-driven insights to support fisheries resource monitoring and decision-making.

## 2. Project Objectives

- Identify fish species with the highest recorded harvest quantities.
- Analyze harvest distribution across fishing areas, fishing modes, and fishing gear categories.
- Develop and evaluate machine learning models for predicting fish harvest quantities.
- Identify fishing areas and species with high observed harvest concentrations to support potential monitoring priorities.
- Present analytical findings through an interactive dashboard.

## 3. Dataset

This project uses the original **NOAA MRIP 2025** dataset.

The raw dataset consists of 18 CSV files organized into three data categories:

- **Catch-level Data:** Contains information about fish species, harvest quantities, and catch records.
- **Trip-level Data:** Contains information about recreational fishing trips and trip characteristics.
- **Size-level Data:** Contains fish size measurements.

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

The raw data is retained in its original form, while the processed datasets are used for data analysis, model evaluation, and dashboard development.

**Supporting Reference:**

The repository also includes the `MRIP-Survey-Variables-for-Web.xls` file in the `references/` directory. This Excel file contains NOAA MRIP survey variable definitions, data types, labels, and code descriptions that serve as supplementary documentation for understanding the dataset.

**Note:** The reference workbook contains worksheets labeled CAL2026. Its variable definitions and codes should be verified against the NOAA MRIP 2025 dataset before being treated as fully equivalent documentation.

**Data Source:** [NOAA Fisheries – Marine Recreational Information Program (MRIP)](https://www.fisheries.noaa.gov/recreational-fishing-data/recreational-fishing-data-downloads).

## 4. Analytics Approach

### 4.1 Descriptive Analytics

Examines recreational fish harvest patterns through the analysis of:

- Harvest distribution by fish species.
- Harvest distribution by fishing area.
- Harvest distribution by fishing mode.
- Harvest distribution by fishing gear.
- Monthly harvest comparison.

### 4.2 Predictive Analytics

Evaluates machine learning models to estimate recreational fish harvest quantities.

Model performance is assessed using the following evaluation metrics:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

Feature importance is also examined to identify variables contributing to the model's predictions.

### 4.3 Prescriptive Analytics

Identifies fishing areas and fish species with high concentrations of observed harvest records.

The findings are used to highlight potential monitoring priorities and support fisheries resource management. These priorities are based on observed harvest patterns rather than optimized resource allocation or individual-level predictions.

## 5. Interactive Dashboard

The project includes an interactive dashboard developed using **Streamlit** and **Plotly**.

The dashboard provides an overview of the analytical findings through the following sections:

1. **Dashboard Overview:** Summarizes total records, total harvest, positive harvest records, and positive harvest rate.
2. **Descriptive Analytics:** Explores harvest distribution across fish species and fishing areas.
3. **Fishing Activity Analysis:** Compares harvest across fishing modes and gear categories.
4. **Temporal Analysis:** Examines monthly harvest distribution.
5. **Predictive Analytics:** Presents model performance comparisons and feature importance.
6. **Prescriptive Analytics:** Highlights harvest concentrations by species and fishing area to identify potential monitoring priorities.

**Live Dashboard:** [NOAA MRIP 2025 Interactive Dashboard](https://noaa-mrip-2025-analytics-357uthkoxly2kcrrfkjdvu.streamlit.app/)

## 6. Repository Structure

```text
NOAA-MRIP-2025-Analytics/
│
├── dashboard/
│   ├── screenshots/
│   │   ├── 01_Dashboard_Overview.png
│   │   ├── 02_Descriptive_Analytics.png
│   │   ├── 03_Fishing_Activity_Analysis.png
│   │   ├── 04_Temporal_Analysis.png
│   │   ├── 05_Predictive_Model_Performance.png
│   │   ├── 06_Predictive_Feature_Importance.png
│   │   ├── 07_Prescriptive_Harvest_Distribution.png
│   │   └── 08_Prescriptive_High_Priority_Areas.png
│   └── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebook/
│   └── NOAA_MRIP_2025_Enterprise_Analytics.ipynb
│
├── pipeline/
│   ├── Pipeline.png
│   └── README.md
│
├── references/
│   └── MRIP-Survey-Variables-for-Web.xls
│
├── report/
│
├── app.py
├── requirements.txt
└── README.md
```

## 7. Tools and Technologies

The following tools and technologies were used throughout the project:

- **Python:** Data processing and analytical programming.
- **Pandas:** Data manipulation and preprocessing.
- **NumPy:** Numerical computation.
- **Scikit-learn:** Machine learning and model evaluation.
- **Plotly:** Interactive data visualization.
- **Streamlit:** Interactive dashboard development.
- **Google Colab:** Data analysis and model development.
- **GitHub:** Project version control and documentation.

## 8. How to Run the Dashboard Locally

To run the dashboard on your local machine:

**Step 1. Clone the repository**

```bash
git clone https://github.com/livleo24/NOAA-MRIP-2025-Analytics.git
```

**Step 2. Navigate to the project directory**

```bash
cd NOAA-MRIP-2025-Analytics
```

**Step 3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**Step 4. Run the Streamlit application**

```bash
streamlit run app.py
```

Make sure the processed CSV files are available in the expected data directory before running the application.

## 9. Project Status

The project covers the following analytical activities:

- Data collection and preprocessing.
- Data integration and preparation.
- Descriptive analytics and data visualization.
- Predictive modeling and model performance evaluation.
- Prescriptive analysis for identifying potential monitoring priorities.
- Interactive dashboard development and deployment.

The predictive model results are interpreted based on their evaluation metrics and compared with baseline models. Model limitations are considered when drawing conclusions from the analysis.

---

**Project:** NOAA MRIP 2025 – Recreational Fish Harvest Analytics  
**Course:** Enterprise Analytics  
**Data Source:** NOAA Fisheries – Marine Recreational Information Program (MRIP)  
**Repository:** [GitHub – NOAA-MRIP-2025-Analytics](https://github.com/livleo24/NOAA-MRIP-2025-Analytics)
