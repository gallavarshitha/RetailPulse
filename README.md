# RetailPulse — E-Commerce Sales Intelligence & Analytics

> An end-to-end data analytics project exploring e-commerce sales, profitability, product performance, regional trends and customer activity using Python, SQL and Power BI.

![Python](https://img.shields.io/badge/Python-Analysis-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Cleaning-informational?logo=pandas)
![SQL](https://img.shields.io/badge/SQL-Analytics-orange)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Status](https://img.shields.io/badge/Status-Completed-success)

## Project Overview

RetailPulse analyzes a sample e-commerce dataset to understand sales performance and profitability. It demonstrates an end-to-end analytics workflow: data inspection and cleaning, exploratory analysis, SQL queries, visualizations, and dashboard development.

## Business Questions

- What are overall sales, profit and profit margin?
- How do sales change over time?
- Which products and categories contribute most to sales?
- Which regions perform best?
- Which customers contribute the most revenue?
- How do discount levels relate to sales and profitability?

## Dataset

The project uses a **synthetic dataset of 1,200 order-line records** covering 2024–2025. It includes order dates, customer IDs, product/category, quantity, unit price, discount, sales, cost, profit and region.

The dataset is generated for learning and portfolio demonstration, not based on real business records.

## Tools & Technologies

| Tool | Purpose |
|---|---|
| Python | Analysis and workflow scripting |
| Pandas | Data manipulation, cleaning and aggregation |
| Matplotlib | Charts and visual exploration |
| SQL | Business queries and aggregation |
| Power BI | Interactive dashboard development |

## Project Workflow

1. **Data Inspection:** Review dataset structure, data types and data quality.
2. **Data Cleaning:** Remove duplicate rows, handle incomplete records used in analysis and convert date fields.
3. **Feature Preparation:** Create month-based fields for time analysis.
4. **Exploratory Analysis:** Aggregate sales and profit by month, category, product, region and customer.
5. **SQL Analysis:** Query KPIs, monthly trends, product rankings, regional results and discount groups.
6. **Visualization:** Create trend and comparison charts.
7. **Dashboard Development:** Build an interactive dashboard using Power BI.
8. **Recommendations:** Use computed results to support business-oriented observations.

## Sample KPIs

| Metric | Result |
|---|---:|
| Total Sales | 636,465.72 |
| Total Profit | 197,780.04 |
| Profit Margin | 31.07% |
| Average Sales per Order Line | 530.39 |
| Dataset Records | 1,200 |

*Currency symbol is intentionally omitted because the synthetic dataset does not specify a currency.*

## Sample Results

The top sales contributors in this generated sample include:

| Product | Sales |
|---|---:|
| Laptop | 218,815.62 |
| Phone | 161,961.92 |
| Desk | 78,855.59 |
| Chair | 46,743.27 |
| Watch | 40,577.88 |

The Python script produces additional breakdowns for product categories, regions and monthly sales.

## Power BI Dashboard

Recommended dashboard visuals:

- **KPI Cards:** Total Sales, Total Profit, Profit Margin, Units Sold, Unique Customers
- **Line Chart:** Monthly Sales Trend
- **Bar Chart:** Sales by Category
- **Bar Chart:** Sales and Profit by Region
- **Product Table:** Product, Sales and Profit
- **Slicers:** Date, Region and Category

See [`powerbi_guide.md`](powerbi_guide.md) for dashboard steps and DAX measures.

## Run the Python Analysis

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/RetailPulse-Ecommerce-Analytics.git
cd RetailPulse-Ecommerce-Analytics
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the script

```bash
python analysis.py
```

The script generates summary CSV files and chart images in the `outputs/` folder.

## Repository Structure

```text
RetailPulse-Ecommerce-Analytics/
├── data/
│   └── sales_data.csv
├── outputs/
│   ├── monthly_sales.csv
│   ├── monthly_sales.png
│   ├── category_performance.csv
│   ├── category_sales.png
│   ├── regional_performance.csv
│   ├── regional_performance.png
│   └── top_products.csv
├── analysis.py
├── queries.sql
├── powerbi_guide.md
├── report.md
├── sample_analysis_output.txt
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Business Recommendations to Investigate

- Prioritize products with strong sales and profit contributions.
- Review regions with lower profit or margin and investigate possible causes.
- Evaluate promotional discounts against profit outcomes, not sales alone.
- Use monthly sales patterns to support inventory and promotional planning.
- Explore customer retention and customer concentration.

Recommendations should be validated against the generated analysis before being presented as definitive findings.

## Limitations

- Dataset is synthetic and not representative of an actual retailer.
- Records are order-line-like entries; average sales per line is not a true order-level average when orders contain multiple lines.
- The dataset does not include returns, shipping costs, marketing channels or customer demographics.
- Results are descriptive, not causal.

## Future Enhancements

- Sales forecasting
- Customer segmentation and RFM analysis
- Cohort and retention analysis
- Return and shipping-cost analysis
- Interactive dashboard screenshots and automated refresh
- More robust order-level schema

## Author

Galla Varshitha 
-Data Analytics Portfolio Project

---

If you found this project useful, feel free to ⭐ the repository.
