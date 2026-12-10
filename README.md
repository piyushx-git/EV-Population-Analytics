# EV Population Analytics | Washington EV Registration Activity

An end-to-end data analytics project exploring Electric Vehicle (EV) title and registration activity in Washington State using Python, SQL, SQLite, and Power BI.

## Project Overview

This project analyzes Washington's Electric Vehicle Title and Registration Activity dataset to understand EV adoption patterns, manufacturer distribution, vehicle technology preferences, geographic distribution, and registration activity.

The project combines data inspection, cleaning, validation, SQL-based analysis, and interactive Power BI visualization to turn a large dataset into meaningful analytical insights.

## Business Objectives

- Analyze EV registration activity over time.
- Understand the distribution of Battery Electric Vehicles (BEVs) and Plug-in Hybrid Electric Vehicles (PHEVs).
- Identify leading EV manufacturers.
- Explore vehicle model distribution.
- Examine geographical patterns across Washington State.
- Analyze electric vehicle range.
- Understand EV title and registration transaction activity.

## Dataset Information

**Dataset:** Washington EV Title and Registration Activity

The original dataset contains:

| Metric                  |     Value |
| ----------------------- | --------: |
| Original records        | 1,964,093 |
| Total columns           |        33 |
| Unique vehicle IDs      |   407,930 |
| Exact duplicate records |        80 |
| Cleaned records         | 1,964,013 |

### Data Cleaning

Data inspection, cleaning, and validation were performed using Python and Pandas.

Key cleaning decisions:

- Inspected the dataset structure, columns, and data types.
- Identified 80 exact duplicate records.
- Removed only the 80 exact duplicate records.
- Retained repeated vehicle IDs because multiple title and registration records can exist for the same vehicle.
- Retained zero electric-range values rather than treating them as duplicates or automatically removing them.

The cleaned dataset contains **1,964,013 records**.

## Tools & Technologies

| Tool     | Purpose                                   |
| -------- | ----------------------------------------- |
| Python   | Data inspection, cleaning, and validation |
| Pandas   | Data manipulation                         |
| SQL      | Data analysis and querying                |
| SQLite   | Database management                       |
| Power BI | Interactive dashboards and visualization  |
|          |                                           |

## Project Structure

```text
EV-Population-Analytics/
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
│   ├── inspect_data.py
│   ├── clean_data.py
│   └── validate_records.py
│
├── sql/
│   └── ev_analysis_queries.sql
│
├── README.md
└── .gitignore
```

*Note: Large CSV datasets and the SQLite database are maintained locally and excluded from GitHub because of their file sizes. The Power BI dashboard and analytical code are included in the repository.*

## Python Analysis

Three Python scripts were developed:

**1. inspect_data.py**

- Inspects the dataset.
- Examines columns and data types.
- Helps understand the structure of the original data.

**2. clean_data.py**

- Identifies exact duplicate records.
- Removes duplicate records.
- Exports the cleaned dataset.

**3. validate_records.py**

- Validates the cleaned dataset.
- Checks record counts and data quality.
- Helps verify the cleaning process.

## SQL Analysis

SQL and SQLite were used to perform structured analysis on the cleaned EV registration dataset.

The analysis covers:

- EV registration activity.
- Manufacturer-wise distribution.
- BEV and PHEV distribution.
- Vehicle model analysis.
- Geographic distribution.
- Electric range analysis.
- Title and registration transaction activity.

SQL queries are available in:

`sql/ev_analysis_queries.sql`

## Power BI Dashboard

The interactive Power BI dashboard presents the EV registration analysis through visualizations and analytical summaries.

**Dashboard file:** `power bi/ev dashboard.pbix`

The dashboard focuses on:

- EV registration trends.
- Manufacturer distribution.
- BEV and PHEV comparisons.
- Vehicle model analysis.
- Geographic distribution.
- Electric range analysis.
- Registration and title transaction activity.

The dashboard is included in this repository so that viewers can download and explore the `.pbix` file using Power BI Desktop.

## Key Data Observations

- The original dataset contains nearly 2 million title and registration records.
- Tesla accounts for 783,656 records in the original dataset.
- Battery Electric Vehicles account for 1,519,482 records in the original dataset.
- Cleaning removed 80 exact duplicate records while preserving other valid records.

**Important analytical distinction:** Title and registration transaction activity represents recorded vehicle title and registration activity. It should not automatically be interpreted as new vehicle sales.

## How to Use This Project

1. Clone or download this repository.
2. Install Python and the required libraries.
3. Obtain the original dataset, `Washington EV Title and Registration Activity`.
4. Place the original CSV inside the `data/` directory.
5. Run the Python inspection, cleaning, and validation scripts.
6. Import the cleaned dataset into SQLite.
7. Execute the SQL queries from the `sql/` directory.
8. Open the Power BI dashboard using Power BI Desktop and configure the data source if necessary.

### Python Requirements

```bash
pip install pandas
```

## Project Outcomes

This project demonstrates practical experience in:

- Working with large real-world datasets.
- Data inspection and preprocessing.
- Data quality validation.
- SQL querying and analytical problem-solving.
- SQLite database management.
- Business intelligence and dashboard development.
- Communicating data-driven insights.

## Author

**Piyush Pawar**

Computer Engineering Student | Aspiring Data Analyst

**Technologies:** Python | SQL | SQLite | Power BI | Excel | GitHub