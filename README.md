<div align="center">

# E-Commerce Decision Intelligence Platform

**An end-to-end Python, SQL, and Streamlit analytics platform transforming 99,441 real Brazilian e-commerce orders into actionable revenue, retention, fulfillment, and marketplace decisions.**

[![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.3+-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10+-11557C?style=for-the-badge)](https://matplotlib.org/)
[![Plotly](https://img.shields.io/badge/Plotly-7.x-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](https://jupyter.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

</div>

---

## Table of Contents

- [Project Introduction](#project-introduction)
- [Business Problem Statement](#business-problem-statement)
- [Project Objectives](#project-objectives)
- [Key Business Insights & Verified KPIs](#key-business-insights--verified-kpis)
- [Dataset Information](#dataset-information)
- [Technology Stack](#technology-stack)
- [Project Architecture](#project-architecture)
- [Data Pipeline Explanation](#data-pipeline-explanation)
- [Notebook-by-Notebook Walkthrough](#notebook-by-notebook-walkthrough)
- [SQL Analytics Layer](#sql-analytics-layer)
- [Interactive Dashboard Features](#interactive-dashboard-features)
- [Dashboard Screenshots](#dashboard-screenshots)
- [Repository Structure](#repository-structure)
- [Installation & Setup (Windows)](#installation--setup-windows)
- [Future Improvements](#future-improvements)
- [Author & Acknowledgements](#author--acknowledgements)
- [License](#license)

---

## Project Introduction

The **E-Commerce Decision Intelligence Platform** is an end-to-end data analytics and business intelligence project built on the public **Brazilian E-Commerce Dataset by Olist**. It follows a complete, reproducible analyst workflow—from raw multi-table ingestion and data quality auditing, through Python and SQLite analytics across 11 Jupyter notebooks, to an interactive 8-page Streamlit executive dashboard.

Every metric, visualization, and business recommendation is computed directly from the genuine transactional records of the Olist marketplace—no synthetic or hardcoded business data is used.

---

## Business Problem Statement

Online marketplaces generate vast transactional data across customers, orders, payments, sellers, products, and logistics—yet raw tables alone cannot answer strategic operating questions such as:

- Where is revenue concentrated geographically, by category, and by customer segment?
- How severe is customer churn, and how heavily does revenue depend on a small share of buyers?
- Which payment methods drive order volume and transaction value?
- Which product categories and marketplace sellers contribute the most to sales?
- How reliable is order fulfillment, and what percentage of deliveries arrive late?

This platform converts those operational questions into verified KPIs, visual diagnostics, SQL reports, and concrete strategic recommendations.

---

## Project Objectives

1. **Audit and clean** 9 relational e-commerce CSV tables containing over 1.5M combined rows without discarding valid business transactions.
2. **Engineer reusable analytical datasets** (cleaned CSVs, merged master pickle artifacts, and a relational SQLite database) supporting repeatable analysis.
3. **Quantify marketplace performance** across revenue, customer retention, geography, product categories, sellers, payments, and delivery reliability.
4. **Provide a dedicated SQL analytics layer** using SQLite for business querying, joins, grouping, filtering, and aggregation.
5. **Deliver an executive-ready Streamlit dashboard** allowing stakeholders to explore KPIs, charts, tables, and data-driven recommendations interactively.

---

## Key Business Insights & Verified KPIs

| Metric | Verified Value | Business Context |
| :--- | :---: | :--- |
| **Total Orders** | **99,441** | Complete order history across 2016–2018 |
| **Total Customers** | **96,096** | Unique buyers identified via `customer_unique_id` |
| **Total Revenue** | **R$16,008,872.12** | Sum of `payment_value` across all payment records |
| **Average Order Value (AOV)** | **R$160.99** | Total revenue divided by total unique orders |
| **Repeat Customer Rate** | **3.12%** | 2,997 repeat buyers vs. 93,099 one-time buyers |
| **Top 10% Customer Revenue Share** | **38.51%** | Significant revenue concentration among high-value buyers |
| **Average Delivery Time** | **12.6 days** | Mean elapsed days from purchase to customer delivery |
| **Late Delivery Rate** | **8.11%** | 7,827 delivered orders arrived after the estimated date |
| **Top Revenue State** | **SP (São Paulo)** | R$5,998,226.96 revenue across 27 Brazilian states |

### Additional Verified Highlights

- **Payments:** `credit_card` is both the most frequently used payment method and the highest revenue generator across **103,886** payment records.
- **Categories:** `beleza_saude` (Health & Beauty) leads sales value at **R$1,441,248.07** (price + freight) across **74** product categories (including `"Unknown"` for imputed missing categories).
- **Sellers:** **3,095** active sellers operate on the platform; the top seller (`4869f7a5dfa277a7dca6462dcf3b52b2`) generated **R$249,640.70** (price + freight).

### Strategic Takeaways

- **Retention opportunity:** With **96.88%** one-time buyers and **38.51%** of revenue coming from the top 10% of customers, loyalty incentives and post-purchase engagement offer the highest long-term upside.
- **Regional balance:** São Paulo (`SP`) anchors revenue, providing a blueprint for targeted growth campaigns in secondary high-potential states.
- **Checkout reliability:** Optimizing the `credit_card` experience and installment options directly supports the platform's dominant revenue channel.
- **Logistics discipline:** Reducing the **8.11%** late delivery rate protects customer satisfaction and repeat-purchase intent.

---

## Dataset Information

This project uses the **Brazilian E-Commerce Public Dataset by Olist**, available publicly on Kaggle:

- **Official Kaggle Link:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Dataset Slug:** `olistbr/brazilian-ecommerce`
- **Tables Included:** 9 CSV files covering customers, orders, order items, payments, reviews, products, sellers, geolocation (1,000,163 rows), and category translations.

Raw and processed datasets are intentionally excluded from Git to keep the repository lightweight and clean. Full file-by-file details and download options are documented in [data/README.md](data/README.md).

---

## Technology Stack

- **Language:** Python 3.11 / 3.13
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Database & Querying:** SQL, SQLite (`sqlite3`)
- **Interactive Web App:** Streamlit
- **Interactive Notebooks:** Jupyter Notebook, IPython Kernel, `nbformat`, `nbclient`
- **Version Control:** Git & GitHub

---

## Project Architecture

```mermaid
flowchart LR
    A["Raw Olist CSVs<br/>(data/raw/)"] --> B["01 Data Understanding<br/>& 02 Data Cleaning"]
    B --> C["Cleaned CSVs<br/>(data/cleaned/)"]
    C --> D["03 EDA &<br/>04 Business Metrics"]
    D --> E["Pickle Artifacts<br/>(master.pkl, order_revenue.pkl)"]
    E --> F["05-10 Domain Analytics<br/>(Customers, Categories, Sellers,<br/>Delivery, Payments, Insights)"]
    F --> G["Additional Pickles &<br/>seller_analysis_summary.csv"]
    A --> H["11 SQL Analysis<br/>(SQLite ETL & Queries)"]
    H --> I["SQLite Database<br/>(data/olist_analytics.db)"]
    E --> J["Streamlit Dashboard<br/>(dashboard/app.py - 8 Pages)"]
    G --> J
    C --> J
    A --> J
```

---

## Data Pipeline Explanation

1. **Raw Ingestion (`01`):** Loads all 9 raw Olist CSV files from `data/raw/` and profiles row counts, dtypes, memory usage, duplicates, and missingness.
2. **Data Cleaning (`02`):** Converts order and review timestamp columns to `datetime`, imputes missing `product_category_name` values with `"Unknown"` to preserve valid order items, removes **261,831** exact duplicate rows from `geolocation`, and exports 9 cleaned CSVs to `data/cleaned/`.
3. **EDA & Core Modeling (`03`–`04`):** Merges relational tables to inspect monthly order trends and revenue growth, computes order-level revenue (`order_revenue`), and persists `notebooks/master.pkl` and `notebooks/order_revenue.pkl`.
4. **Domain Analytics (`05`–`10`):** Runs deep-dive analyses on customer retention (`05`), product categories (`06`), seller performance (`07` → `data/cleaned/seller_analysis_summary.csv`), delivery SLA (`08` → `notebooks/delivery_data.pkl`), payment behavior (`09` → `notebooks/payment_data.pkl`, `order_payment_summary.pkl`, `master_payment.pkl`), and consolidated business insights (`10`).
5. **SQL Analytics (`11`):** Loads 7 core raw tables into `data/olist_analytics.db` and executes relational SQL queries across customers, orders, and payments.
6. **Presentation Layer (`dashboard/app.py`):** Caches pickle artifacts and CSV datasets with `@st.cache_data` and serves 8 interactive analytics pages in Streamlit using absolute `BASE_DIR`-anchored paths.

---

## Notebook-by-Notebook Walkthrough

| # | Notebook | Purpose | Key Output / Artifact |
| :-: | :--- | :--- | :--- |
| 01 | `01_Data_Understanding.ipynb` | Schema inspection, memory profiling, null & duplicate audit across all 9 CSVs | Data quality summary & profiling tables |
| 02 | `02_Data_Cleaning.ipynb` | Date parsing, category imputation (`"Unknown"`), geolocation deduplication | 9 cleaned CSVs in `data/cleaned/` |
| 03 | `03_Exploratory_Data_Analysis.ipynb` | Multi-table joins and monthly order volume analysis | Merged EDA views & trend chart |
| 04 | `04_Business_Metrics_Analysis.ipynb` | Core KPIs: total revenue, AOV, MoM growth, state & payment breakdowns | `master.pkl`, `order_revenue.pkl` |
| 05 | `05_Customer_Analysis.ipynb` | Repeat vs. one-time buyers, order frequency, top 1% / top 10% customer value | Customer retention & revenue charts |
| 06 | `06_Product_Category_Analysis.ipynb` | Category revenue, items sold, and average item price ranking | Top category summary & charts |
| 07 | `07_Seller_Analysis.ipynb` | Seller orders, revenue, average value, and order-vs-revenue scatter analysis | `data/cleaned/seller_analysis_summary.csv` |
| 08 | `08_Delivery_Analysis.ipynb` | Delivery lead time, estimated vs. actual variance, on-time & late rates by state | `delivery_data.pkl` |
| 09 | `09_Payment_Analysis.ipynb` | Payment method share, installment distributions, value buckets, multi-payment orders | `payment_data.pkl`, `order_payment_summary.pkl`, `master_payment.pkl` |
| 10 | `10_Business_Insights.ipynb` | Executive synthesis of revenue, retention, geography, payments, and high-value buyers | Consolidated business KPI summary |
| 11 | `11_SQL_Analysis.ipynb` | Builds relational SQLite DB (7 tables) and runs analytical SQL queries | `data/olist_analytics.db` |

---

## SQL Analytics Layer

Notebook [`11_SQL_Analysis.ipynb`](notebooks/11_SQL_Analysis.ipynb) creates a local SQLite database (`data/olist_analytics.db`) populated with 7 normalized marketplace tables:

| Table | Rows |
| :--- | ---: |
| `customers` | 99,441 |
| `orders` | 99,441 |
| `order_items` | 112,650 |
| `payments` | 103,886 |
| `products` | 32,951 |
| `reviews` | 99,224 |
| `sellers` | 3,095 |

The notebook demonstrates core SQL analytics patterns including `SELECT` / `LIMIT`, `COUNT(*)` and `COUNT(DISTINCT ...)`, `GROUP BY`, `HAVING` filtering, and multi-table `INNER JOIN` aggregations across `customers`, `orders`, and `payments` to compute state-level order volume and total revenue directly in SQL.

---

## Interactive Dashboard Features

Built with **Streamlit** ([`dashboard/app.py`](dashboard/app.py)), the dashboard organizes analytics into **8 sidebar-navigated pages**:

1. **Executive Overview** — Headline KPIs (Total Orders, Total Customers, Total Revenue, AOV) and Top 10 States by Revenue bar chart.
2. **Customer Analysis** — Total, Repeat, and One-time customer KPIs, repeat rate, distribution chart, and Top 10% customer revenue share insight.
3. **Geographic Performance** — Top state KPI, states covered, Top 10 States revenue chart, and detailed state performance table (Revenue, Orders, Customers).
4. **Payment Analysis** — Most-used and highest-revenue payment methods, payment record count, side-by-side usage & revenue bar charts, and average payment value table.
5. **Product Categories** — Top revenue category, category revenue, total categories, Top 10 sales value chart (price + freight), and performance table.
6. **Seller Performance** — Active seller count, top seller ID & revenue, Top 10 Sellers bar chart, and top sellers summary table.
7. **Delivery Performance** — Average delivery time, late orders count, late delivery rate, and delivery time histogram.
8. **Business Recommendations** — Dynamically populated strategic insight cards covering customer retention, geographic expansion, payment optimization, and delivery improvement.

---

## Dashboard Screenshots

Real captures from the live running Streamlit application (`http://localhost:8501`):

### Executive Overview
![Executive Overview](docs/screenshots/executive_overview.png)

### Product Categories
![Product Categories](docs/screenshots/product_categories.png)

### Seller Performance
![Seller Performance](docs/screenshots/seller_performance.png)

### Payment Analysis
![Payment Analysis](docs/screenshots/payment_analysis.png)

### Delivery Performance
![Delivery Performance](docs/screenshots/delivery_performance.png)

### Business Recommendations
![Business Recommendations](docs/screenshots/business_recommendations.png)

---

## Repository Structure

```text
ecommerce-decision-intelligence/
├── dashboard/
│   └── app.py                              # 8-page interactive Streamlit dashboard
├── notebooks/
│   ├── 01_Data_Understanding.ipynb         # Data profiling & quality audit
│   ├── 02_Data_Cleaning.ipynb              # Cleaning & transformation pipeline
│   ├── 03_Exploratory_Data_Analysis.ipynb  # Table merges & monthly trends
│   ├── 04_Business_Metrics_Analysis.ipynb  # Core KPIs & master.pkl generation
│   ├── 05_Customer_Analysis.ipynb          # Retention & customer value analysis
│   ├── 06_Product_Category_Analysis.ipynb  # Category sales & volume analysis
│   ├── 07_Seller_Analysis.ipynb            # Seller performance & summary export
│   ├── 08_Delivery_Analysis.ipynb          # Delivery times & late-order analysis
│   ├── 09_Payment_Analysis.ipynb           # Payment methods & installments
│   ├── 10_Business_Insights.ipynb          # Consolidated executive findings
│   └── 11_SQL_Analysis.ipynb               # SQLite DB creation & SQL queries
├── data/
│   └── README.md                           # Dataset guide & download instructions
├── docs/
│   └── screenshots/                        # Live dashboard screenshots
├── .gitignore                              # Excludes venv, caches, datasets, DB, pickles
├── LICENSE                                 # MIT License
├── README.md                               # Portfolio documentation
└── requirements.txt                        # Python dependencies
```

---

## Installation & Setup (Windows)

### 1. Clone the Repository

```powershell
git clone https://github.com/raghavbaijal/ecommerce-decision-intelligence.git
cd ecommerce-decision-intelligence
```

### 2. Create and Activate a Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Download the Olist Dataset

Place all 9 CSV files from the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) into `data/raw/`.

Using the Kaggle CLI:

```powershell
pip install kaggle
kaggle datasets download -d olistbr/brazilian-ecommerce -p data/raw --unzip
```

Or via PowerShell from the public Kaggle download endpoint (see [data/README.md](data/README.md) for details):

```powershell
New-Item -ItemType Directory -Force -Path data/raw | Out-Null
Invoke-WebRequest -Uri "https://www.kaggle.com/api/v1/datasets/download/olistbr/brazilian-ecommerce" -OutFile "olist.zip"
Expand-Archive -Path "olist.zip" -DestinationPath "data/raw" -Force
Remove-Item "olist.zip"
```

### 5. Run the Data Pipeline Notebooks

Execute notebooks in numerical order from `notebooks/`:

```text
01_Data_Understanding.ipynb
  → 02_Data_Cleaning.ipynb
  → 03_Exploratory_Data_Analysis.ipynb
  → 04_Business_Metrics_Analysis.ipynb   (creates master.pkl, order_revenue.pkl)
  → 05_Customer_Analysis.ipynb
  → 06_Product_Category_Analysis.ipynb
  → 07_Seller_Analysis.ipynb             (creates seller_analysis_summary.csv)
  → 08_Delivery_Analysis.ipynb           (creates delivery_data.pkl)
  → 09_Payment_Analysis.ipynb            (creates payment_data.pkl, order_payment_summary.pkl, master_payment.pkl)
  → 10_Business_Insights.ipynb
  → 11_SQL_Analysis.ipynb                (creates data/olist_analytics.db)
```

### 6. Launch the Streamlit Dashboard

```powershell
.\venv\Scripts\python.exe -m streamlit run dashboard/app.py
```

The dashboard opens locally at **http://localhost:8501**.

---

## Future Improvements

- **Interactive global filters:** Add sidebar date-range, state, and payment-type filters shared across dashboard pages.
- **English category labels:** Join `product_category_name_translation.csv` into category views for English display alongside original Portuguese names.
- **Unified dark-theme charts:** Style Matplotlib figures (or migrate key visuals to Plotly) to match Streamlit's dark theme seamlessly with interactive hover tooltips.
- **RFM & cohort retention analysis:** Add customer lifecycle cohorts and RFM segmentation to quantify repeat-purchase decay over time.
- **Automated pipeline script:** Package notebooks `02`, `04`, `07`, `08`, `09`, and `11` into a single CLI script (`src/run_pipeline.py`) for one-command reproducibility.
- **Predictive modeling:** Build delivery-delay risk classification and review-score prediction models using historical order and logistics features.
- **Automated testing & CI:** Add `pytest` checks for data-cleaning invariants and KPI reconciliation via GitHub Actions.

---

## Author & Acknowledgements

**Raghav Baijal**  
GitHub: [@raghavbaijal](https://github.com/raghavbaijal)  
Repository: [ecommerce-decision-intelligence](https://github.com/raghavbaijal/ecommerce-decision-intelligence)

- **Dataset:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) on Kaggle.
- **Original Base Project Credit:** Initial project structure and analytics concept by Pakalapati Rahul, engineered, debugged, executed end-to-end, and documented into a reproducible portfolio platform.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
