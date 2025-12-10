# customerlabs-data-engineer-assessment
Data Engineer assessment submission for CustomerLabs
Author: Gowtham N
Role Applied: Data Engineer
Company: CustomerLabs

📌 Overview

This repository contains my complete submission for the CustomerLabs Data Engineer Assessment.
It includes the ETL pipeline, data modelling, dbt transformations, scripts, dashboards, and documentation.

📂 Repository Structure
customerlabs-data-engineer-assessment/
│
├── data/                      # Raw sample data files
├── dbt_project/               # dbt models, seeds, snapshots, profiles
├── scripts/                   # Python ETL / streaming scripts
├── sql_queries/               # SQL answers for the assessment
├── screenshots/               # Execution/output screenshots
├── architecture/              # Pipeline diagrams / flowcharts
│
├── README.md                  # Documentation (this file)
└── worklog.md                 # Steps taken, notes & timeline

🚀 Tasks Completed
✔️ 1. Data Extraction & Loading (ETL)

Python script to extract data from raw sources

Clean & format datasets

Load into DuckDB / BigQuery / local storage (based on requirement)

✔️ 2. Data Modelling

Designed staging, intermediate, and mart models

Implemented transformations using dbt

Added tests, sources, schema.yml

✔️ 3. SQL Queries

Analysed data using optimized SQL

Included CTEs, window functions, aggregates, joins

Answers available in /sql_queries/

✔️ 4. Streaming / Batch Processing

Python script simulating streaming ingestion

Real-time input processing (if required by task)

✔️ 5. Reporting / Dashboard

Created metrics using

Power BI

Google Looker Studio

Dashboard screenshots included in /screenshots/

✔️ 6. Documentation

ETL pipeline architecture

dbt project explanation

Step-by-step execution instructions

🏗️ Architecture Diagram

A simple overview of the pipeline (replace with your actual diagram):

Raw Data → Python ETL → Staging (dbt) → Models → Data Marts → Dashboard


(Actual diagram stored in /architecture/architecture.png)

▶️ How to Run This Project
Option 1: Run ETL Locally
python scripts/etl.py

Option 2: Run dbt Models
dbt build

Option 3: View Dashboard

Dashboard link:
👉 Add your Looker Studio / Power BI link here

📊 Technologies Used

Python

DuckDB / BigQuery

dbt Core

SQL

Pandas

Power BI / Looker Studio

GitHub
