-- ============================================================
-- BANKING CUSTOMER ANALYTICS — SQL Analysis
-- Author: Ankush Kumar Jaiswal
-- Database: SQLite
-- Dataset: 3,000 banking customers with 25 features
-- ============================================================
-- Business Context: A mid-size bank wants to understand its 
-- customer base to improve retention, cross-sell products,
-- and optimize risk management strategies.
-- ============================================================

-- ============================================================
-- 1. DATA OVERVIEW & QUALITY CHECK
-- ============================================================

-- 1.1 Total records and column verification
SELECT COUNT(*) AS total_customers FROM banking;

-- 1.2 Check for NULL values across key columns
SELECT
    SUM(CASE WHEN Age IS NULL THEN 1 ELSE 0 END) AS null_age,
    SUM(CASE WHEN "Estimated Income" IS NULL THEN 1 ELSE 0 END) AS null_income,
    SUM(CASE WHEN Nationality IS NULL THEN 1 ELSE 0 END) AS null_nationality,
    SUM(CASE WHEN "Loyalty Classification" IS NULL THEN 1 ELSE 0 END) AS null_loyalty,
    SUM(CASE WHEN "Risk Weighting" IS NULL THEN 1 ELSE 0 END) AS null_risk
FROM banking;

-- 1.3 Quick statistical summary
SELECT
    MIN(Age) AS min_age,
    MAX(Age) AS max_age,
    ROUND(AVG(Age), 1) AS avg_age,
    MIN("Estimated Income") AS min_income,
    MAX("Estimated Income") AS max_income,
    ROUND(AVG("Estimated Income"), 2) AS avg_income
FROM banking;


-- ============================================================
-- 2. CUSTOMER SEGMENTATION BY INCOME
-- ============================================================

-- Business Question: How are customers distributed across 
-- income bands, and which segment generates the most deposits?

-- 2.1 Income Band Distribution
SELECT
    CASE
        WHEN "Estimated Income" < 100000 THEN 'Low (<100K)'
        WHEN "Estimated Income" BETWEEN 100000 AND 300000 THEN 'Mid (100K-300K)'
        ELSE 'High (>300K)'
    END AS income_band,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM banking), 1) AS pct_of_total,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits,
    ROUND(AVG("Saving Accounts"), 2) AS avg_savings,
    ROUND(AVG("Checking Accounts"), 2) AS avg_checking
FROM banking
GROUP BY income_band
ORDER BY avg_deposits DESC;

-- 2.2 Income Band vs Loyalty Tier Cross-Analysis
SELECT
    CASE
        WHEN "Estimated Income" < 100000 THEN 'Low'
        WHEN "Estimated Income" BETWEEN 100000 AND 300000 THEN 'Mid'
        ELSE 'High'
    END AS income_band,
    "Loyalty Classification",
    COUNT(*) AS customer_count,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits
FROM banking
GROUP BY income_band, "Loyalty Classification"
ORDER BY income_band, customer_count DESC;


-- ============================================================
-- 3. LOYALTY & RETENTION ANALYSIS
-- ============================================================

-- Business Question: Which loyalty tiers have the highest 
-- value, and what drives tier progression?

-- 3.1 Loyalty Tier Summary
SELECT
    "Loyalty Classification" AS loyalty_tier,
    COUNT(*) AS total_customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits,
    ROUND(AVG("Saving Accounts"), 2) AS avg_savings,
    ROUND(AVG("Amount of Credit Cards"), 1) AS avg_credit_cards,
    ROUND(AVG("Properties Owned"), 1) AS avg_properties,
    ROUND(AVG("Risk Weighting"), 1) AS avg_risk
FROM banking
GROUP BY "Loyalty Classification"
ORDER BY avg_income DESC;

-- 3.2 High-Value Customer Profile (Top 10% by deposits)
SELECT
    "Loyalty Classification",
    Nationality,
    Occupation,
    COUNT(*) AS count,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits
FROM banking
WHERE "Bank Deposits" >= (
    SELECT "Bank Deposits" 
    FROM banking 
    ORDER BY "Bank Deposits" DESC 
    LIMIT 1 OFFSET (SELECT COUNT(*) / 10 FROM banking)
)
GROUP BY "Loyalty Classification", Nationality, Occupation
HAVING COUNT(*) >= 5
ORDER BY avg_deposits DESC
LIMIT 15;


-- ============================================================
-- 4. RISK ASSESSMENT
-- ============================================================

-- Business Question: How does risk weighting correlate with 
-- product usage and customer demographics?

-- 4.1 Risk Distribution
SELECT
    "Risk Weighting" AS risk_level,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM banking), 1) AS pct_total,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Loans"), 2) AS avg_loans,
    ROUND(AVG("Credit Card Balance"), 2) AS avg_cc_balance
FROM banking
GROUP BY "Risk Weighting"
ORDER BY risk_level;

-- 4.2 High-Risk Customers Deep Dive
SELECT
    CASE
        WHEN Age < 30 THEN '18-29'
        WHEN Age BETWEEN 30 AND 44 THEN '30-44'
        WHEN Age BETWEEN 45 AND 59 THEN '45-59'
        ELSE '60+'
    END AS age_group,
    COUNT(*) AS high_risk_count,
    ROUND(AVG("Bank Loans"), 2) AS avg_loans,
    ROUND(AVG("Credit Card Balance"), 2) AS avg_cc_balance,
    ROUND(AVG("Estimated Income"), 2) AS avg_income
FROM banking
WHERE "Risk Weighting" >= 4
GROUP BY age_group
ORDER BY high_risk_count DESC;


-- ============================================================
-- 5. PRODUCT CROSS-SELL OPPORTUNITIES
-- ============================================================

-- Business Question: Which product combinations are most 
-- common, and where are cross-sell gaps?

-- 5.1 Product Adoption Rates
SELECT
    'Credit Cards' AS product,
    COUNT(CASE WHEN "Amount of Credit Cards" > 0 THEN 1 END) AS holders,
    ROUND(COUNT(CASE WHEN "Amount of Credit Cards" > 0 THEN 1 END) * 100.0 / COUNT(*), 1) AS adoption_pct
FROM banking
UNION ALL
SELECT
    'Bank Loans',
    COUNT(CASE WHEN "Bank Loans" > 0 THEN 1 END),
    ROUND(COUNT(CASE WHEN "Bank Loans" > 0 THEN 1 END) * 100.0 / COUNT(*), 1)
FROM banking
UNION ALL
SELECT
    'Foreign Currency',
    COUNT(CASE WHEN "Foreign Currency Account" > 0 THEN 1 END),
    ROUND(COUNT(CASE WHEN "Foreign Currency Account" > 0 THEN 1 END) * 100.0 / COUNT(*), 1)
FROM banking
UNION ALL
SELECT
    'Business Lending',
    COUNT(CASE WHEN "Business Lending" > 0 THEN 1 END),
    ROUND(COUNT(CASE WHEN "Business Lending" > 0 THEN 1 END) * 100.0 / COUNT(*), 1)
FROM banking;

-- 5.2 Customers with Single Product (Cross-sell targets)
SELECT
    "Loyalty Classification",
    COUNT(*) AS single_product_customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income
FROM banking
WHERE (
    (CASE WHEN "Amount of Credit Cards" > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN "Bank Loans" > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN "Foreign Currency Account" > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN "Business Lending" > 0 THEN 1 ELSE 0 END)
) = 1
GROUP BY "Loyalty Classification"
ORDER BY single_product_customers DESC;


-- ============================================================
-- 6. DEMOGRAPHIC INSIGHTS
-- ============================================================

-- Business Question: How do demographics influence banking 
-- behavior and which segments should we target?

-- 6.1 Age Group Analysis
SELECT
    CASE
        WHEN Age < 25 THEN '18-24 (Gen Z)'
        WHEN Age BETWEEN 25 AND 34 THEN '25-34 (Young Professional)'
        WHEN Age BETWEEN 35 AND 44 THEN '35-44 (Mid Career)'
        WHEN Age BETWEEN 45 AND 54 THEN '45-54 (Senior)'
        ELSE '55+ (Pre-Retirement)'
    END AS age_group,
    COUNT(*) AS customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits,
    ROUND(AVG("Saving Accounts"), 2) AS avg_savings,
    ROUND(AVG("Amount of Credit Cards"), 1) AS avg_cards,
    ROUND(AVG("Properties Owned"), 1) AS avg_properties
FROM banking
GROUP BY age_group
ORDER BY customers DESC;

-- 6.2 Top 10 Nationalities by Average Income
SELECT
    Nationality,
    COUNT(*) AS customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits,
    ROUND(AVG("Risk Weighting"), 1) AS avg_risk
FROM banking
GROUP BY Nationality
HAVING COUNT(*) >= 20
ORDER BY avg_income DESC
LIMIT 10;

-- 6.3 Top 10 Occupations by Financial Profile
SELECT
    Occupation,
    COUNT(*) AS customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits") + AVG("Saving Accounts"), 2) AS avg_total_savings,
    ROUND(AVG("Bank Loans"), 2) AS avg_loans
FROM banking
GROUP BY Occupation
HAVING COUNT(*) >= 5
ORDER BY avg_income DESC
LIMIT 10;


-- ============================================================
-- 7. CUSTOMER LIFETIME VALUE (CLV) PROXY
-- ============================================================

-- Business Question: Who are our most valuable customers 
-- and what defines them?

-- 7.1 CLV Score (composite ranking)
SELECT
    "Client ID",
    Name,
    "Loyalty Classification",
    "Estimated Income",
    "Bank Deposits",
    "Risk Weighting",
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


-- ============================================================
-- 8. FEE STRUCTURE OPTIMIZATION
-- ============================================================

-- Business Question: Is the fee structure aligned with 
-- customer value and risk?

SELECT
    "Fee Structure",
    COUNT(*) AS customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits,
    ROUND(AVG("Risk Weighting"), 1) AS avg_risk,
    ROUND(AVG("Amount of Credit Cards"), 1) AS avg_cards,
    "Loyalty Classification" AS most_common_loyalty
FROM banking
GROUP BY "Fee Structure", "Loyalty Classification"
ORDER BY "Fee Structure", customers DESC;


-- ============================================================
-- 9. TEMPORAL ANALYSIS — CUSTOMER ACQUISITION TRENDS
-- ============================================================

-- Business Question: When did the bank acquire the most 
-- customers, and how has quality changed over time?

SELECT
    SUBSTR("Joined Bank", 7, 4) AS join_year,
    COUNT(*) AS new_customers,
    ROUND(AVG("Estimated Income"), 2) AS avg_income_of_cohort,
    ROUND(AVG("Risk Weighting"), 1) AS avg_risk_of_cohort,
    ROUND(AVG("Bank Deposits"), 2) AS avg_deposits_of_cohort
FROM banking
GROUP BY join_year
ORDER BY join_year;


-- ============================================================
-- 10. EXECUTIVE SUMMARY QUERY
-- ============================================================

-- One-shot query for dashboard KPIs
SELECT
    COUNT(*) AS total_customers,
    COUNT(DISTINCT Nationality) AS nationalities_served,
    COUNT(DISTINCT Occupation) AS occupations_covered,
    ROUND(AVG("Estimated Income"), 2) AS avg_income,
    ROUND(SUM("Bank Deposits"), 2) AS total_deposits,
    ROUND(SUM("Bank Loans"), 2) AS total_loans,
    ROUND(AVG("Risk Weighting"), 2) AS avg_risk_score,
    ROUND(AVG("Amount of Credit Cards"), 1) AS avg_cards_per_customer
FROM banking;
