# EV Population Analytics

An end-to-end data analytics project exploring Electric Vehicle (EV) population and registration activity in Washington State. This project uses Python, SQLite, SQL, and Power BI to clean, analyze, and visualize EV data, uncovering insights into manufacturers, vehicle types, geographic distribution, and trends over time.

## Project Overview

The project analyzes Washington State's Electric Vehicle Title and Registration Activity dataset to understand patterns in EV-related transactions.

The analysis focuses on:
- Battery Electric Vehicles (BEVs) and Plug-in Hybrid Electric Vehicles (PHEVs).
- Manufacturer-wise transaction activity.
- Geographic distribution across counties and cities.
- Year-wise transaction trends.
- Electric range and vehicle model-year analysis.

## Dataset

**Source:** Washington State EV Title and Registration Activity dataset.

| Dataset Detail | Value |
|---|---:|
| Original Records | 1,964,093 |
| Records After Cleaning | 1,964,013 |
| Duplicate Records Removed | 80 |
| Dataset Columns | 33 |
| Unique Vehicle IDs | Approximately 407,930 |
| Manufacturers | 54 |

The dataset contains vehicle title and registration activity records. A single vehicle may appear multiple times because of different registration or title transactions.

**Important:** Transaction records should not be interpreted as EV sales or the exact number of registered EVs. The analysis measures recorded title and registration activity.

## Tools & Technologies

- **Python:** Data cleaning, inspection, and validation.
- **Pandas:** Data manipulation and preprocessing.
- **SQLite:** Database storage and querying.
- **SQL:** Data analysis and extraction.
- **Power BI:** Interactive dashboards and visual analytics.
- **Git & GitHub:** Version control and project publishing.

## Data Preparation

The dataset was inspected, cleaned, and validated before analysis.

Key preparation steps:
1. Inspected the original dataset and its structure.
2. Identified and removed 80 duplicate records.
3. Prepared the cleaned dataset for analysis.
4. Stored the cleaned data in an SQLite database.
5. Performed analytical queries using SQL.
6. Used the processed data to build interactive Power BI dashboards.

## Power BI Dashboard

The report contains four interactive dashboard pages.

### 1. EV Overview

Provides a high-level overview of EV transaction activity.

- Total Transaction Records
- Unique Vehicles
- Total Manufacturers
- Average Electric Range
- EV Type Distribution
- Year-wise Transaction Trends
- Top Manufacturers
- Top Counties
- Geographic Distribution
- Top EV Models

![EV Overview](dashboard-previews/ev%20overview.jpg)

### 2. Manufacturer Analysis

Examines transaction activity across EV manufacturers.

- Top 10 Manufacturers by Transaction Records
- Manufacturer Transaction Trends Over Time
- Average Electric Range by Manufacturer
- BEV vs PHEV Distribution by Manufacturer
- Manufacturer Transaction Share

![Manufacturer Analysis](dashboard-previews/manufacturer%20analysis.jpg)

### 3. Geographic Analysis

Explores the geographic distribution of EV transaction activity across Washington State.

- Total Counties
- BEV and PHEV Distribution
- EV Transaction Records by County
- Top 10 Counties by Transaction Records
- BEV vs PHEV by County
- Top 10 Cities by Transaction Records
- County-wise Transaction Share

![Geographic Analysis](dashboard-previews/geographic%20analysis.jpg)

### 4. EV Trends & Growth

Analyzes historical EV transaction activity and year-over-year changes.

- Year-wise Transaction Trends
- Year-over-Year Transaction Growth
- BEV vs PHEV Transaction Trends
- Top 5 Manufacturers' Transaction Trends
- Top 10 Vehicle Model Years by Transaction Records

![EV Trends & Growth](dashboard-previews/ev%20trends.jpg)

## SQL Analysis

SQL was used to explore the dataset and answer analytical questions related to:

- EV transaction activity by year.
- BEV and PHEV distribution.
- Top manufacturers and vehicle models.
- County-wise and city-wise transaction activity.
- Average electric range.
- Manufacturer performance and trends.

The SQL analysis contains 22 queries.

## Project Structure

```text
EV-Population-Analytics/
│
├── dashboard-previews/
│   ├── ev overview.jpg
│   ├── ev trends.jpg
│   ├── geographic analysis.jpg
│   └── manufacturer analysis.jpg
│
├── data/
│   ├── ev_population.csv
│   └── ev_population_cleaned.csv
│
├── database/
│   └── ev_analysis.db
│
├── power bi/
│   └── ev dashboard.pbix
│
├── python/
│   ├── clean_data.py
│   ├── inspect_data.py
│   └── validate_records.py
│
├── results/
│
├── sql/
│   └── ev_analysis_queries.sql
│
├── ev dashboard.pdf
├── .gitignore
└── README.md
```

## Key Takeaways

- The dataset contains substantially more BEV transaction records than PHEV transaction records.
- Tesla, Nissan, Chevrolet, Ford, and BMW are among the leading manufacturers by transaction records in the analysis.
- EV transaction activity varies across counties and cities.
- Year-wise transaction activity provides insight into changes in recorded registration and title activity over time.

These findings describe the available dataset and should not be interpreted as direct EV sales figures or total registered vehicle counts.

## Project Files

- **Power BI Report:** `power bi/ev dashboard.pbix`
- **Dashboard PDF:** `ev dashboard.pdf`
- **Cleaned Dataset:** `data/ev_population_cleaned.csv`
- **SQLite Database:** `database/ev_analysis.db`
- **SQL Queries:** `sql/ev_analysis_queries.sql`

## Author

Piysh Pawar | Aspiring Data Analyst
