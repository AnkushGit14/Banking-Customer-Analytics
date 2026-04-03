<p align="center">
  <img src="images/03_correlation_heatmap.png" alt="Banking Analytics" width="800"/>
</p>

<h1 align="center">Banking Customer Analytics & Segmentation</h1>

<p align="center">
  <strong>Identifying High-Value Customers, Cross-Sell Opportunities & Risk Patterns</strong><br>
  <em>An end-to-end analysis of 3,000 banking customers using Python, SQL & Power BI</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/SQL-SQLite-green?style=flat-square&logo=sqlite" alt="SQL"/>
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-yellow?style=flat-square&logo=powerbi" alt="Power BI"/>
  <img src="https://img.shields.io/badge/Pandas-2.0+-purple?style=flat-square&logo=pandas" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Status-Completed-success?style=flat-square" alt="Status"/>
</p>

---

## ðŸŽ¯ Business Problem

> **A mid-size bank is struggling with customer retention and low product adoption rates.** Management needs data-driven answers to three critical questions:
> 1. *"Who are our most valuable customers, and what defines them?"*
> 2. *"Where are the biggest cross-sell opportunities in our existing base?"*
> 3. *"How can we better manage risk while growing our loan portfolio?"*

This project analyzes **3,000 customers across 25 dimensions** to generate actionable recommendations for the bank's retention, sales, and risk teams.

---

## ðŸ“Š Key Findings at a Glance

| Metric | Value |
|--------|-------|
| Total Customers Analyzed | **3,000** |
| Nationalities Served | **36** |
| Average Customer Age | **41 years** |
| Average Income | **$210K** |
| Total Deposits Under Management | **$1.5B+** |
| High-Risk Customers (Score 4-5) | **~40%** |

---

## ðŸ” Analysis Deep-Dive

### 1. Customer Demographics

<p align="center">
  <img src="images/01_demographics_overview.png" alt="Demographics" width="800"/>
</p>

**Key Insights:**
- Customer base is **evenly distributed** across age groups (18-65+), indicating a mature, diversified portfolio
- **Mid-income segment (100K-300K)** forms the largest customer group â€” primary target for product upsells
- **Jade loyalty tier** has the highest count, suggesting most customers are in the **entry-level tier** with room for progression
- 36 nationalities served â€” **American, Canadian, and Australian** customers dominate the base

### 2. Financial Behavior

<p align="center">
  <img src="images/02_financial_analysis.png" alt="Financial Analysis" width="800"/>
</p>

**Key Insights:**
- **Strong positive correlation** between savings and checking accounts â€” customers who save also maintain active checking
- **High-income customers don't always have the highest deposits** â€” opportunity to engage under-deposited HNWIs
- Significant **deposit variance within each income band** â€” behavioral factors matter more than income alone
- **Platinum loyalty tier** customers have 2.5x higher average deposits than Jade tier

### 3. Feature Correlations

<p align="center">
  <img src="images/03_correlation_heatmap.png" alt="Correlation" width="800"/>
</p>

**Key Insights:**
- **Bank Deposits â†” Savings (strongest positive)**: These products are complementary, not competitive
- **Credit Cards â†” Credit Card Balance (obvious but confirmed)**: More cards = more balance â€” monitor for risk
- **Age shows weak correlation with most financial metrics** â€” age-based marketing assumptions may be flawed
- **Risk Weighting has minimal correlation with income** â€” high earners can also be high risk

### 4. Risk Assessment

<p align="center">
  <img src="images/04_risk_analysis.png" alt="Risk Analysis" width="800"/>
</p>

**Key Insights:**
- Risk levels are **roughly uniformly distributed** (1-5) across the customer base
- **Higher risk customers tend to have slightly higher bank loans** â€” expected but quantifiable
- Income doesn't predict risk â€” **risk management models should focus on behavioral signals**, not demographics
- The 30-44 age group has the **highest concentration of high-risk customers**

### 5. Product Adoption & Cross-Sell

<p align="center">
  <img src="images/05_product_analysis.png" alt="Product Analysis" width="800"/>
</p>

**Key Insights:**
- **Nearly 100% adoption** for credit cards, loans, and savings â€” core products are well-penetrated
- **Foreign Currency & Business Lending** have **near-universal adoption** too â€” may need deeper product-level analysis
- A significant number of customers hold **all 4 products** â€” these are the most engaged and should be treated as VIPs
- Single-product customers represent the **#1 cross-sell priority** â€” focus retention efforts here

### 6. Customer Acquisition Trends

<p align="center">
  <img src="images/06_acquisition_trends.png" alt="Acquisition Trends" width="800"/>
</p>

**Key Insights:**
- Customer acquisition has been **relatively stable** across years in the dataset
- The **average income of new cohorts** fluctuates â€” recent cohorts may have different financial profiles
- Year-over-year analysis helps the marketing team **evaluate campaign effectiveness** historically

---

## ðŸ’¡ Business Recommendations

Based on this analysis, I recommend the following actions:

### For the Retention Team:
1. **Implement a Loyalty Tier Acceleration Program** â€” Middle-tier customers (Silver/Gold) show highest engagement; fast-track them to reduce churn
2. **Flag single-product customers** for proactive outreach before they become inactive

### For the Sales Team:
3. **Target mid-income customers with bundled product offers** â€” they form the largest segment with room for product adoption growth
4. **Create HNW-specific deposit campaigns** â€” high-income customers are under-depositing relative to their capacity

### For the Risk Team:
5. **Decouple risk models from demographic assumptions** â€” income and age are poor predictors of risk in this dataset
6. **Implement behavioral scoring** using product usage patterns, transaction frequency, and deposit volatility

---

## ðŸ› ï¸ Technical Stack

| Category | Tools |
|----------|-------|
| **Language** | Python 3.13 |
| **Data Analysis** | Pandas, NumPy |
| **Visualization** | Matplotlib, Seaborn |
| **Database** | SQLite (for SQL analysis) |
| **Dashboard** | Power BI Desktop |
| **Environment** | Jupyter Notebook / VS Code |

---

## ðŸ“ Project Structure

```
Banking-Customer-Analytics/
â”‚
â”œâ”€â”€ data/
â”‚   â””â”€â”€ Banking.csv                      # Raw dataset (3,000 records Ã— 25 features)
â”‚
â”œâ”€â”€ notebooks/
â”‚   â”œâ”€â”€ banking_eda.py                   # Complete EDA with visualizations
â”‚   â””â”€â”€ generate_charts.py              # Chart generation script
â”‚
â”œâ”€â”€ sql/
â”‚   â””â”€â”€ banking_analysis.sql            # 10 business-focused SQL queries
â”‚
â”œâ”€â”€ images/
â”‚   â”œâ”€â”€ 01_demographics_overview.png    # Customer demographics
â”‚   â”œâ”€â”€ 02_financial_analysis.png       # Financial behavior charts
â”‚   â”œâ”€â”€ 03_correlation_heatmap.png      # Feature correlations
â”‚   â”œâ”€â”€ 04_risk_analysis.png            # Risk assessment
â”‚   â”œâ”€â”€ 05_product_analysis.png         # Product adoption rates
â”‚   â””â”€â”€ 06_acquisition_trends.png       # Customer acquisition timeline
â”‚
â”œâ”€â”€ reports/
â”‚   â””â”€â”€ (Power BI dashboard â€” link below)
â”‚
â”œâ”€â”€ .gitignore
â”œâ”€â”€ requirements.txt
â”œâ”€â”€ LICENSE
â””â”€â”€ README.md
```

---

## ðŸ—„ï¸ SQL Analysis Highlights

The [`sql/banking_analysis.sql`](sql/banking_analysis.sql) file contains **10 business-focused queries** covering:

```sql
-- Example: Customer Lifetime Value (CLV) Proxy Score
SELECT
    "Client ID", Name, "Loyalty Classification",
    ROUND(
        ("Estimated Income" / (SELECT MAX("Estimated Income") FROM banking)) * 30 +
        ("Bank Deposits" / (SELECT MAX("Bank Deposits") FROM banking)) * 30 +
        ("Saving Accounts" / (SELECT MAX("Saving Accounts") FROM banking)) * 20 +
        (("Amount of Credit Cards" * 1.0) / (SELECT MAX("Amount of Credit Cards") FROM banking)) * 10 +
        ((5 - "Risk Weighting") / 4.0) * 10
    , 2) AS clv_score
FROM banking
ORDER BY clv_score DESC
LIMIT 20;
```

| # | Query Theme | SQL Concepts Used |
|---|-------------|-------------------|
| 1 | Data Quality Check | `COUNT`, `SUM`, `CASE`, NULLs |
| 2 | Income Segmentation | `CASE`, `GROUP BY`, Aggregates |
| 3 | Loyalty Ã— Income Cross-Tab | Multi-column `GROUP BY` |
| 4 | Loyalty Tier Profiling | `AVG`, `COUNT`, `ORDER BY` |
| 5 | High-Value Customer Profiling | Subquery, `HAVING`, `LIMIT OFFSET` |
| 6 | Risk Distribution | `GROUP BY`, Percentage Calculation |
| 7 | Product Adoption Rates | `UNION ALL`, Conditional Aggregation |
| 8 | Cross-Sell Targets | `CASE` expressions, Product counting |
| 9 | Customer Acquisition Trends | `SUBSTR`, Date parsing, Cohort analysis |
| 10 | Executive KPI Dashboard | Multi-metric aggregation |

---

## ðŸš€ Getting Started

```bash
# Clone the repository
git clone https://github.com/AnkushGit14/Banking-Customer-Analytics.git
cd Banking-Customer-Analytics

# Create virtual environment
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the analysis
cd notebooks
python banking_eda.py

# Or run SQL queries
sqlite3 banking.db < sql/banking_analysis.sql
```

---

## ðŸ“Š Power BI Dashboard

> *Dashboard link will be added after deployment*

<!-- Add your Power BI dashboard screenshot here once exported -->

---

## ðŸ“ Dataset Source

- **Source**: Synthetic banking customer dataset
- **Records**: 3,000 customers
- **Features**: 25 columns covering demographics, financial products, risk metrics, and loyalty classification
- **Quality**: Zero missing values, zero duplicates â€” clean dataset suitable for production analysis

---

## ðŸ‘¨â€ðŸ’» Author

**Ankush Kumar Jaiswal**  
NIT Raipur | Data Analyst

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/ankush-jaiswal-nitrr/)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-black?style=flat-square&logo=github)](https://github.com/AnkushGit14)
[![Email](https://img.shields.io/badge/Email-Contact-red?style=flat-square&logo=gmail)](mailto:thisisankushjaiswal@gmail.com)

---

## ðŸ“„ License

This project is licensed under the MIT License â€” see the [LICENSE](LICENSE) file for details.
