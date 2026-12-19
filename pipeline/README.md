# Data Pipeline Documentation

## 1. Overview

This document describes the data pipeline developed for the NOAA MRIP 2025 Recreational Fish Harvest Analytics project.

The pipeline transforms the original NOAA MRIP 2025 datasets into an integrated analytical dataset. The resulting data is used for descriptive, predictive, and prescriptive analytics, as well as dashboard development.

The pipeline implementation is available in the Google Colab notebook located in the `notebook/` directory.

## 2. Data Sources

The project uses 18 original CSV files from NOAA MRIP 2025, divided into three data categories:

| Dataset | Description | Files |
|---|---|---:|
| CATCH | Fish species and harvest records | 6 |
| TRIP | Recreational fishing trip information | 6 |
| SIZE | Fish size measurement records | 6 |
| **Total** | | **18** |

All original datasets are stored in `data/raw/`.

## 3. Data Pipeline Workflow

### 3.1 Data Ingestion and Inspection

The original CSV files are loaded from the raw data directory. Initial inspection is performed to understand dataset dimensions, column names, data types, and consistency across the six sampling waves.

### 3.2 Data Quality Assessment

The datasets are examined through several validation procedures:

- Missing value analysis.
- Duplicate record analysis.
- Data type validation.
- Inconsistent categorical value inspection.
- Relationship and key validation across datasets.

These procedures help identify data quality issues before integration.

### 3.3 Data Cleaning and Preparation

Working copies of the datasets are prepared for further processing. Relevant variables and integration keys are standardized, and missing values are investigated based on their patterns and analytical relevance.

### 3.4 Data Integration

The datasets are integrated through the following process:

1. SIZE records are aggregated by `ID_CODE` and `SP_CODE`.
2. The aggregated SIZE measurements are integrated with CATCH using `ID_CODE` and `SP_CODE`.
3. TRIP information is integrated with the CATCH-SIZE dataset using `ID_CODE`.
4. The resulting dataset is validated to check row preservation, matching records, and key consistency.

A left join is used during integration to preserve the CATCH records.

### 3.5 Modeling Dataset Preparation

The integrated dataset is prepared for predictive modeling through:

- Feature investigation and selection.
- Target variable definition using `HARVEST`.
- Group-based train-test splitting using `ID_CODE`.
- Numerical and categorical feature preprocessing.
- Missing value imputation and categorical encoding.
- Final preprocessing validation.

### 3.6 Analytical Processing

The prepared data is used to perform:

- **Descriptive Analytics:** Analyze harvest distribution by species, fishing area, fishing mode, gear, and month.
- **Predictive Analytics:** Train and evaluate machine learning models and compare their performance against baseline models.
- **Prescriptive Analytics:** Identify monitoring priorities based on observed harvest patterns.

### 3.7 Data Export

The integrated dataset and analytical outputs are exported as CSV files and stored in `data/processed/`.

These files are subsequently used as data sources for the Streamlit dashboard.

## 4. Pipeline Outputs

| Output File | Purpose |
|---|---|
| `integrated_data.csv` | Integrated analytical dataset |
| `overall_summary.csv` | Overall harvest summary |
| `species_summary.csv` | Harvest summary by species |
| `area_summary.csv` | Harvest summary by fishing area |
| `mode_summary.csv` | Harvest summary by fishing mode |
| `gear_summary.csv` | Harvest summary by fishing gear |
| `monthly_summary.csv` | Monthly harvest summary |
| `model_performance.csv` | Predictive model evaluation results |
| `feature_importance.csv` | Predictive model feature importance |

The output files are stored in `data/processed/`.

## 5. Pipeline Implementation

The complete implementation, including Python code, data validation, preprocessing, integration, and analytical processing, is documented in:

`notebook/NOAA_MRIP_2025_Enterprise_Analytics.ipynb`

## 6. Tools and Technologies

- Python
- Google Colab
- Pandas and NumPy
- Scikit-learn
- Streamlit
- Plotly

### Data Pipeline Diagram

The following diagram illustrates the end-to-end data pipeline developed for this project.

![NOAA MRIP 2025 Data Pipeline](Pipeline.png)
