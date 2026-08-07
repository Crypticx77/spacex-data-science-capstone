# SpaceX Falcon 9 Landing Outcome Analysis

**Author:** Haris Nawaz

This repository contains the completed notebooks, application code, datasets, and supporting outputs for the IBM Data Science Capstone project. The project examines SpaceX Falcon 9 launch and first-stage landing outcomes through data collection, data wrangling, exploratory analysis, interactive visualization, and machine-learning classification.

## Project workflow

1. Collect launch data from the SpaceX REST API.
2. Scrape Falcon 9 launch records from Wikipedia.
3. Clean and transform launch and landing data.
4. Explore launch outcomes with SQL.
5. Analyze relationships through statistical visualizations.
6. Map launch sites and nearby infrastructure with Folium.
7. Build an interactive Plotly Dash dashboard.
8. Train and evaluate classification models for landing prediction.

## Repository contents

| File | Description |
|---|---|
| `01_spacex_data_collection_api_completed.ipynb` | SpaceX API data collection |
| `02_spacex_web_scraping_completed.ipynb` | Wikipedia web-scraping workflow |
| `03_spacex_data_wrangling_completed.ipynb` | Data cleaning and landing-label preparation |
| `04_spacex_eda_sql_completed.ipynb` | SQL exploratory data analysis |
| `05_spacex_eda_visualization_completed.ipynb` | Exploratory visualization and feature preparation |
| `06_spacex_folium_launch_site_analysis_completed.ipynb` | Interactive geographical analysis |
| `06_spacex_launch_sites_interactive_map.html` | Exported Folium map |
| `07_spacex_dash_dashboard.py` | Plotly Dash dashboard application |
| `07_dashboard_*.png` | Dashboard result screenshots |
| `08_spacex_machine_learning_prediction_completed.ipynb` | Classification modelling and evaluation |
| `dataset_part_*.csv` | Prepared datasets produced across the workflow |
| `spacex_*.csv` and `Spacex.csv` | Supporting launch datasets |
| `my_data1.db` | SQLite database used for SQL analysis |

## Principal findings

- Launch-site performance and landing success improved over the program's history.
- KSC LC-39A recorded the strongest observed site success rate in the analyzed sample.
- Payload mass, orbit, launch site, and booster configuration jointly influenced landing outcomes.
- Logistic Regression, Support Vector Machine, and K-Nearest Neighbors each achieved 83.3% accuracy on the held-out test sample.

## Running the project

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

Open the notebooks with Jupyter:

```bash
jupyter notebook
```

Run the dashboard:

```bash
python 07_spacex_dash_dashboard.py
```

Then open the local address displayed in the terminal.

