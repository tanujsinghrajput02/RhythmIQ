# RhythmIQ
RhythmIQ – An end-to-end Azure Data Engineering and Intelligence Platform for music streaming analytics using Azure Data Factory, Azure Databricks, PySpark, SQL, Delta Lake, and Medallion Architecture, designed for scalable data processing, automated ETL pipelines, and business intelligence.
# RhythmIQ 🎵

### End-to-End Azure Data Engineering & Intelligence Platform

![Azure](https://img.shields.io/badge/Microsoft%20Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-FF3621?style=for-the-badge&logo=databricks&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta%20Lake-00ADD8?style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

---

## 📌 Project Overview

RhythmIQ is an end-to-end cloud data engineering platform designed to process, transform, and organize music streaming data into analytics-ready datasets.

The project demonstrates a modern Azure data engineering architecture using metadata-driven incremental ingestion, Medallion Architecture, Apache Spark, Delta Lake, Unity Catalog, Slowly Changing Dimensions, and automated Databricks workflow deployment.

The objective is to transform raw operational data into structured, reliable, and historically tracked datasets that can support downstream business intelligence and analytics.

---

## 🎯 Business Objectives

- Automate data ingestion from operational databases.
- Reduce unnecessary full-data processing through incremental ingestion.
- Implement a structured Bronze, Silver, and Gold architecture.
- Improve data quality through validation and transformation.
- Maintain historical changes in dimensional data.
- Build reusable and metadata-driven data pipelines.
- Automate workflow deployment and execution.
- Prepare analytics-ready datasets for business reporting.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["Azure SQL Database<br/>Operational Data"] --> B["Azure Data Factory<br/>Incremental Ingestion"]

    B --> C["ADLS Gen2<br/>Bronze Layer - Parquet"]

    C --> D["Azure Databricks<br/>Auto Loader + PySpark"]

    D --> E["Silver Layer<br/>Delta Lake"]

    E --> F["Lakeflow Declarative Pipelines<br/>AUTO CDC"]

    F --> G["Gold Layer<br/>Dimensional Tables + SCD Type 2"]

    G -.-> H["Future BI and Analytics"]

    I["Unity Catalog"] -.-> E
    I -.-> G

    J["Databricks Asset Bundles"] -.-> D
    J -.-> F

    K["GitHub<br/>Version Control"] -.-> B
    K -.-> J

    style A fill:#0078D4,color:#fff
    style B fill:#0078D4,color:#fff
    style C fill:#CD7F32,color:#fff
    style E fill:#C0C0C0,color:#222
    style G fill:#D4AF37,color:#222
    style D fill:#FF3621,color:#fff
    style F fill:#FF3621,color:#fff
    style J fill:#FF3621,color:#fff
    style K fill:#24292e,color:#fff
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Azure SQL Database | Operational source database |
| Azure Data Factory | Data ingestion and orchestration |
| Azure Data Lake Storage Gen2 | Cloud data storage |
| Azure Databricks | Distributed data processing |
| Apache Spark / PySpark | Data transformation |
| Delta Lake | Transactional data storage |
| Unity Catalog | Data governance and organization |
| Databricks Auto Loader | Incremental file ingestion |
| Lakeflow Declarative Pipelines | Declarative data transformations |
| AUTO CDC | Change processing and SCD implementation |
| Jinja2 | Dynamic SQL generation |
| Databricks Asset Bundles | Workflow deployment and configuration |
| Git and GitHub | Source control and collaboration |

---

## 📂 Medallion Architecture

### 🥉 Bronze Layer — Raw Data

The Bronze layer stores raw data ingested from Azure SQL Database through Azure Data Factory.

Key implementations:

- Metadata-driven ingestion pipeline.
- Parameterized datasets and linked services.
- Incremental extraction using watermark columns.
- Dynamic table and file paths.
- Parquet-based storage.
- Watermark tracking using JSON files.

### 🥈 Silver Layer — Cleaned and Transformed Data

The Silver layer processes raw Bronze data using Azure Databricks and PySpark.

Key implementations:

- Incremental file ingestion using Auto Loader.
- Schema inference and evolution.
- Data cleaning and transformation.
- Duplicate handling.
- Reusable transformation utilities.
- Structured Streaming checkpoints.
- Delta Lake storage.
- Unity Catalog table registration.

### 🥇 Gold Layer — Analytics-Ready Data

The Gold layer organizes transformed data into dimensional tables for downstream analytics.

Key implementations:

- Lakeflow Declarative Pipelines.
- AUTO CDC flows.
- Slowly Changing Dimension Type 2.
- Historical dimension tracking.
- Data quality expectations.
- Fact and dimension table processing.

---

## 🔄 Metadata-Driven Incremental Ingestion

Azure Data Factory uses a parameterized pipeline to ingest multiple source tables through a reusable workflow.

The ingestion process follows these stages:

1. Read table configuration.
2. Retrieve the previous watermark.
3. Extract incremental source records.
4. Store records in the Bronze layer.
5. Evaluate whether incremental data exists.
6. Update the watermark for subsequent execution.

### Source Tables

| Table | Watermark Column |
|---|---|
| DimUser | updated_at |
| DimArtist | updated_at |
| DimTrack | updated_at |
| DimDate | date |
| FactStream | stream_timestamp |

This approach reduces repetitive pipeline development and supports configurable ingestion across multiple tables.

---

## 🧠 Dynamic SQL Generation

RhythmIQ uses Jinja2 templates to generate SQL queries dynamically.

The implementation demonstrates:

- Configurable table aliases.
- Dynamic column selection.
- Metadata-driven joins.
- Reusable SQL templates.
- Reduced repetitive SQL development.

---

## 🕒 Slowly Changing Dimension Type 2

SCD Type 2 is implemented using Lakeflow AUTO CDC to preserve historical changes in dimensional records.

The implementation uses:

- Business keys to identify records.
- Timestamp-based sequencing.
- Historical record preservation.
- Current and historical record tracking.
- Automatically maintained start and end timestamps.

### Observed DimUser Results

| Record Type | Count |
|---|---:|
| Current records | 500 |
| Historical records | 70 |
| Total records | 570 |

---

## ⚙️ Databricks Asset Bundles

Databricks Asset Bundles are used to manage workflow and pipeline deployment through YAML-based configuration.

The configured workflow contains two dependent tasks:

```mermaid
flowchart LR
    A["Silver Layer<br/>PySpark Notebook"] --> B["Gold Layer<br/>Lakeflow Pipeline"]

    style A fill:#0078D4,color:#fff
    style B fill:#FF3621,color:#fff
```

### Deployment Commands

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run rhythmiq_job -t dev
```

The public configuration requires environment-specific setup before deployment.

---

## 📊 Project Execution Results

The following results were observed during project execution and validation.

| Gold Table | Record Count |
|---|---:|
| DimUser | 570 |
| DimTrack | 500 |
| DimDate | 365 |
| FactStream | 1,000 |
| **Total** | **2,435** |

### Execution Summary

| Metric | Result |
|---|---|
| Gold tables | 4 |
| Gold records | 2,435 |
| Current user records | 500 |
| Historical user records | 70 |
| Workflow execution time | Approximately 3 minutes |
| Databricks workflow status | Successful |
| GitHub source integration | Completed |

These results represent a development-scale demonstration rather than a production-scale performance benchmark.

---

## 📁 Repository Structure

```text
RhythmIQ/
│
├── databricks/
│   ├── resources/
│   │   ├── rhythmiq_dab_etl.pipeline.yml
│   │   └── rhythmiq_workflow.job.yml
│   │
│   ├── src/
│   │   ├── silver/
│   │   │   └── silver_Dimensions.ipynb
│   │   │
│   │   ├── gold/
│   │   │   └── dlt/
│   │   │       └── transformations/
│   │   │           ├── DimUser.py
│   │   │           ├── DimTrack.py
│   │   │           ├── DimDate.py
│   │   │           └── DimFactStream.py
│   │   │
│   │   └── Jinja/
│   │       └── Jinja_notebook.ipynb
│   │
│   ├── utils/
│   │   └── transformations.py
│   │
│   ├── databricks.yml
│   └── requirements.txt
│
├── dataset/
├── factory/
├── linkedService/
├── pipeline/
├── .gitignore
├── publish_config.json
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Microsoft Azure subscription
- Azure SQL Database
- Azure Data Factory
- Azure Data Lake Storage Gen2
- Azure Databricks workspace
- Unity Catalog
- Databricks CLI
- Git

### Clone the Repository

```bash
git clone https://github.com/tanujsinghrajput02/RhythmIQ.git
cd RhythmIQ
```

### Environment Configuration

1. Provision the required Azure resources.
2. Create Bronze, Silver, and Gold storage containers.
3. Configure Azure SQL source tables and sample data.
4. Configure ADF linked services and datasets.
5. Initialize table-specific watermark files.
6. Configure Unity Catalog storage credentials and external locations.
7. Update environment-specific storage paths and catalog references.
8. Authenticate the Databricks CLI.
9. Validate the bundle configuration before deployment.

For existing Databricks resources, review deployment bindings before running the bundle to avoid creating duplicate resources.

---

## 🔐 Security and Governance

The project demonstrates the use of:

- Azure Managed Identity.
- Azure role-based access control.
- Unity Catalog.
- Storage credentials and external locations.
- Environment-specific deployment configuration.
- GitHub feature branches and pull requests.

Credentials and access tokens should never be committed to source control.

---

## 📷 Project Screenshots

Project execution screenshots will be added to demonstrate:

- Azure Data Factory ingestion pipeline.
- Bronze, Silver, and Gold storage layers.
- Unity Catalog tables.
- Lakeflow pipeline execution.
- SCD Type 2 historical records.
- Databricks workflow execution.
- Asset Bundle deployment.

---

## 📈 Current Status and Future Enhancements

### Implemented

- Azure-based data engineering architecture.
- Metadata-driven ingestion.
- Medallion Architecture.
- PySpark transformations.
- Delta Lake integration.
- Unity Catalog integration.
- SCD Type 2.
- Databricks workflow deployment.
- GitHub version control.

### Future Enhancements

- Complete end-to-end incremental CDC validation.
- Improve watermark consistency and duplicate handling.
- Extend Gold layer dimensional coverage.
- Add automated data quality tests.
- Implement CI/CD pipelines.
- Configure isolated development and production environments.
- Integrate Power BI or another analytics platform.
- Add monitoring and alerting.

---

## 📚 Key Learnings

Through this project, I gained hands-on experience in:

- Designing cloud-based data engineering pipelines.
- Building metadata-driven ETL workflows.
- Working with Azure cloud services.
- Processing data using Apache Spark.
- Managing incremental ingestion and historical data.
- Implementing modern lakehouse architecture.
- Deploying workflows using Databricks Asset Bundles.
- Managing source code through Git and GitHub.

---

## 🙏 Acknowledgements

This project was developed as a hands-on learning and portfolio implementation inspired by Ansh Lamba's Spotify Azure Data Engineering project tutorial.

[Tutorial Reference](https://youtu.be/vJM0wDrTRxI)

---

## 👨‍💻 Author

### Tanuj Singh Rajput

Data Engineer | Generative AI | Software Engineer

Interested in building cloud-native data platforms,
scalable data pipelines, and AI-powered solutions.

- [GitHub](https://github.com/tanujsinghrajput02)
- [LinkedIn](https://www.linkedin.com/in/tanuj-singh-rajput-515554260/)

---

⭐ If you find this project useful, consider giving the repository a star.
