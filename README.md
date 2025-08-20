# Happiness Data Pipeline Project Created by Macy Stephens

   End-to-end data pipeline: ingestion → transformation → quality checks → storage (SQLite) → API access

## 📁 Project Structure
```
data-pipeline-project/
│── data/
│   ├── HappinessIndexData.csv               # happiness index dataset
│   ├── raw/                     # auto-created
│   └── clean/                   # auto-created
│── ingest.py                    # copy raw CSV into raw/
│── transform.py                 # clean & standardize data
│── quality_check.py             # data quality report + rule checks
│── load.py                      # load cleaned data to SQLite
│── api.py                       # optional API to expose data
│── queries.sql                  # SQL queries for happiness data
│── requirements.txt
│── README.md
```

## 🚀 How to Run (step-by-step)
1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ingest structured data**
   ```bash
   python ingest.py
   ```

3. **Transform / clean**
   ```bash
   python transform.py
   ```

4. **Data quality checks**
   ```bash
   python quality_check.py
   ```

5. **Load to SQLite**
   ```bash
   python load.py
   ```

7. **Query the warehouse**
   ```bash
   # Requires sqlite3 CLI installed
   sqlite3 data/happiness_index.db < happiness_queries.sql
   ```

8. **(Optional) Start the API**
   ```bash
   python api.py
   # Open http://127.0.0.1:5001 or http://127.0.0.1:5001/happiness_index to try endpoints
   ```

## 🧭 Lineage
`data/HappinessIndexData.csv` → `data/raw/HappinessIndexData_raw.csv` → `data/clean/HappinessIndexData_clean.csv` → `data/happiness_index.db (happiness index table table)`

##For more information check out my case study, The Global Happiness & Digital Behavior: https://public.tableau.com/app/profile/macy.stephens/viz/ACaseStudyGlobalHappinessDigitalbehavior/CaseStudy

##References: Kemp, Simon. Digital 2024: Global Overview Report. DataReportal, 2024. https://datareportal.com/reports/digital-2024-global-overview-report 
Kemp, Simon. Digital 2023: Global Overview Report. DataReportal, 2023. https://datareportal.com/reports/digital-2023-global-overview-report
Kemp, Simon. Digital 2022: Global Overview Report. DataReportal, 2022. https://datareportal.com/reports/digital-2022-global-overview-report
Helliwell, John F., Richard Layard, Jeffrey Sachs, and Jan-Emmanuel De Neve, editors. World Happiness Report 2024. Sustainable Development Solutions Network, 2024. https://data.worldhappiness.report
