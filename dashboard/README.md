# NOAA MRIP 2025 Dashboard

## Overview

The NOAA MRIP 2025 Dashboard is an interactive dashboard developed using Streamlit to explore recreational fish harvest patterns based on the NOAA Marine Recreational Information Program (MRIP) 2025 dataset.

The dashboard presents descriptive, temporal, predictive, and prescriptive analytics to support the understanding of fishing activity and identify areas that may require greater monitoring attention.

## Dashboard Features

### 1. Dashboard Overview
Provides a summary of fishing records, total harvest, positive harvest records, and positive harvest rate.

### 2. Descriptive Analytics
Explores harvest distribution across fish species and fishing areas, highlighting the species and locations with the highest observed harvest.

### 3. Fishing Activity Analysis
Compares harvest quantities across fishing modes and fishing gear categories.

### 4. Temporal Analysis
Presents monthly harvest comparisons to examine the distribution of observed harvest over the available reporting period.

### 5. Predictive Analytics
Displays model performance comparisons using MAE, RMSE, and R-squared, along with feature importance to show the relative contribution of input variables.

### 6. Prescriptive Analytics
Highlights harvest concentrations by fish species and fishing area, and identifies areas with higher observed harvest that may deserve monitoring attention.

**Note:** Predictive model evaluation results are based on the original test-set evaluation. Dashboard filters do not retrain the predictive models. Prescriptive monitoring priorities are based on observed harvest records, not individual-level model predictions.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Scikit-learn

## Access the Dashboard

[Open NOAA MRIP 2025 Dashboard](https://noaa-mrip-2025-analytics-357uthkoxly2kcrrfkdjavu.streamlit.app/)

## Dashboard Screenshots

The screenshots below document the main sections of the interactive dashboard.

### Dashboard Overview
![Dashboard Overview](screenshots/01_Dashboard_Overview.png)

### Descriptive Analytics
![Descriptive Analytics](screenshots/02_Descriptive_Analytics.png)

### Fishing Activity Analysis
![Fishing Activity Analysis](screenshots/03_Fishing_Activity_Analysis.png)

### Temporal Analysis
![Temporal Analysis](screenshots/04_Temporal_Analysis.png)

### Predictive Analytics
![Predictive Model Performance](screenshots/05_Predictive_Model_Performance.png)

![Predictive Feature Importance](screenshots/06_Predictive_Feature_Importance.png)

### Prescriptive Analytics
![Prescriptive Harvest Distribution](screenshots/07_Prescriptive_Harvest_Distribution.png)

![Prescriptive High Priority Areas](screenshots/08_Prescriptive_High_Priority_Areas.png)

## Running the Dashboard Locally

1. Clone this repository.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Run the Streamlit application:

   `streamlit run app.py`

**Note:** The dashboard requires the processed CSV files in the repository's `data/processed/` directory.
