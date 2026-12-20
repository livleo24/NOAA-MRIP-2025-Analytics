# Data Pipeline Documentation

## 1. Overview

This document describes the data pipeline developed for the **NOAA MRIP 2025 – Recreational Fish Harvest Analytics** project.

The project processes the original NOAA Marine Recreational Information Program (MRIP) 2025 datasets into an integrated analytical dataset. The resulting data is used to perform descriptive, predictive, and prescriptive analytics and to develop an interactive dashboard.

The complete data processing and analytical workflow is implemented using Python in Google Colab. Original and processed datasets are stored in Google Drive, while the project documentation, notebook, and dashboard application are maintained in this GitHub repository.

## 2. Data Sources

This project uses 18 original CSV files from the NOAA MRIP 2025 dataset, consisting of three data categories:

| Dataset | Description | Number of Files |
|---|---|---:|
| CATCH | Fish species and harvest records | 6 |
| TRIP | Recreational fishing trip information | 6 |
| SIZE | Fish size measurement records | 6 |
| **Total** | | **18** |

The original datasets are organized in the `data/raw/` directory.

## 3. Data Pipeline Workflow

### 3.1 Data Ingestion and Initial Inspection

The original NOAA MRIP 2025 CSV files are loaded from Google Drive using Google Colab and Python.

Initial data inspection is performed to examine:

- Dataset dimensions and column names.
- Data types and variable characteristics.
- Missing values and duplicate records.
- Data consistency across the available datasets.

### 3.2 Data Quality Assessment

Data quality is assessed to identify potential issues before data integration and further analysis.

The assessment includes:

- Missing value analysis.
- Duplicate record checks.
- Data type inspection.
- Examination of categorical variables.
- Validation of relevant keys used for dataset integration.

### 3.3 Data Cleaning and Preparation

The datasets are prepared for integration and further analysis. This process includes reviewing missing values, checking data consistency, and identifying relevant variables.

Missing values are evaluated based on their distribution and analytical relevance rather than automatically removing all incomplete records.

Additional data preparation and feature engineering are performed to support the analytical and predictive modeling stages.

### 3.4 Data Integration

The CATCH, TRIP, and SIZE datasets are integrated to create a consolidated analytical dataset.

The integration process consists of:

1. Aggregating SIZE records by `ID_CODE` and `SP_CODE`.
2. Joining the aggregated SIZE data with CATCH using `ID_CODE` and `SP_CODE`.
3. Integrating TRIP information using `ID_CODE`.
4. Validating the resulting integrated dataset.

A left join is applied during integration to preserve the CATCH records.

### 3.5 Predictive Modeling Preparation

The integrated dataset is prepared for predictive modeling through the following steps:

- Defining `HARVEST` as the target variable.
- Investigating and selecting relevant features.
- Splitting the data into training and testing sets using `ID_CODE` as the grouping variable.
- Preprocessing numerical and categorical features.
- Applying missing value imputation and categorical encoding.
- Validating the final modeling dataset.

### 3.6 Analytical Processing

The prepared dataset is used to perform three types of analytics:

**Descriptive Analytics**

Examines recreational fish harvest patterns across different dimensions, including:

- Fish species.
- Fishing areas.
- Fishing modes.
- Fishing gear.
- Monthly harvest patterns.

**Predictive Analytics**

Applies machine learning models to estimate fish harvest quantities. Model performance is evaluated using regression metrics and compared against baseline models.

**Prescriptive Analytics**

Identifies potential fisheries monitoring priorities based on observed and predicted harvest patterns across fishing areas and fish species.

### 3.7 Data Export

The integrated dataset and analytical results are exported as CSV files and stored in the `data/processed/` directory.

These processed files are subsequently used as data sources for the Streamlit dashboard.

## 4. Pipeline Outputs

The pipeline produces the following processed datasets:

| Output File | Description |
|---|---|
| `integrated_data.csv` | Consolidated analytical dataset |
| `overall_summary.csv` | Overall harvest summary |
| `species_summary.csv` | Harvest summary by fish species |
| `area_summary.csv` | Harvest summary by fishing area |
| `mode_summary.csv` | Harvest summary by fishing mode |
| `gear_summary.csv` | Harvest summary by fishing gear |
| `monthly_summary.csv` | Monthly harvest summary |
| `model_performance.csv` | Predictive model evaluation results |
| `feature_importance.csv` | Predictive model feature importance |

All processed output files are stored in `data/processed/`.

In addition to the processed datasets, the project produces three main deliverables:

- **Python Notebook** – Documents the data processing, preprocessing, integration, and analytical workflow.
- **Streamlit Dashboard** – Presents interactive visualizations and analytical findings.
- **Final Report** – Documents the project background, methodology, analysis, findings, and recommendations.

## 5. Pipeline Implementation

The complete data processing and analytics implementation is documented in the following notebook:

`notebook/NOAA_MRIP_2025_Enterprise_Analytics.ipynb`

The notebook contains the Python implementation for:

- Data loading and initial inspection.
- Data quality assessment.
- Data cleaning and preparation.
- Dataset integration.
- Feature engineering and predictive modeling preparation.
- Descriptive, predictive, and prescriptive analytics.
- Data export for dashboard development.

## 6. Dashboard Development

The processed datasets are used to develop an interactive dashboard using **Streamlit** and **Plotly**.

The dashboard presents the results of the descriptive, predictive, and prescriptive analytics. It also provides interactive filters that allow users to explore recreational fish harvest patterns and potential fisheries monitoring priorities.

The dashboard application is available in the root directory of this repository:

`app.py`

The required Python packages are listed in:

`requirements.txt`

## 7. Tools and Technologies

The project uses the following tools and technologies:

| Tool / Technology | Purpose |
|---|---|
| Python | Data processing and analytical implementation |
| Google Colab | Notebook environment for data processing and analysis |
| Google Drive | Storage for original and processed datasets |
| Pandas | Data manipulation and processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model evaluation |
| Streamlit | Interactive dashboard development |
| Plotly | Data visualization |

## 8. Data Pipeline Diagram

The following diagram illustrates the end-to-end data processing workflow, from the original NOAA MRIP 2025 datasets to the analytical outputs and interactive dashboard.

![NOAA MRIP 2025 Data Pipeline](Pipeline.png)
