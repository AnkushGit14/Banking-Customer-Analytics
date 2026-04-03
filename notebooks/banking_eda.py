"""
Banking Customer Analytics — Exploratory Data Analysis
Author: Ankush Kumar Jaiswal
===============================================================
Business Objective: Analyze 3,000 banking customers to uncover
actionable insights for customer segmentation, risk management,
product cross-selling, and retention strategies.
===============================================================
"""

# ============================================================
# 1. SETUP & DATA LOADING
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')

# -- Plot Configuration --
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'

# Create images directory if not exists
os.makedirs('../images', exist_ok=True)

# Load data
df = pd.read_csv('../data/Banking.csv', encoding='utf-8-sig')
print(f"Dataset loaded: {df.shape[0]} customers, {df.shape[1]} features")
print(f"\nColumns:\n{list(df.columns)}")

# ============================================================
# 2. DATA QUALITY ASSESSMENT
# ============================================================

print("\n" + "="*60)
print("DATA QUALITY REPORT")
print("="*60)

print(f"\nShape: {df.shape}")
print(f"Missing Values:\n{df.isnull().sum().sum()} total missing values")
print(f"\nData Types:\n{df.dtypes.value_counts()}")
print(f"\nDuplicate Rows: {df.duplicated().sum()}")

# Fix column name (BOM character)
if df.columns[0].startswith('\ufeff'):
    df.columns = [df.columns[0].replace('\ufeff', '')] + list(df.columns[1:])

# Convert date column
df['Joined Bank'] = pd.to_datetime(df['Joined Bank'], format='%d-%m-%Y')
df['Join Year'] = df['Joined Bank'].dt.year

# Create income bands
bins = [0, 100000, 300000, float('inf')]
labels = ['Low (<100K)', 'Mid (100K-300K)', 'High (>300K)']
df['Income Band'] = pd.cut(df['Estimated Income'], bins=bins, labels=labels)

# Create age groups
df['Age Group'] = pd.cut(df['Age'], bins=[0, 25, 35, 45, 55, 100],
                         labels=['18-25', '26-35', '36-45', '46-55', '55+'])

# ============================================================
# 3. VISUALIZATION 1: CUSTOMER DEMOGRAPHICS OVERVIEW
# ============================================================

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Customer Demographics Overview', fontsize=16, fontweight='bold', y=1.02)

# Age Distribution
axes[0, 0].hist(df['Age'], bins=30, color='#3498db', edgecolor='white', alpha=0.85)
axes[0, 0].axvline(df['Age'].mean(), color='#e74c3c', linestyle='--', label=f"Mean: {df['Age'].mean():.0f}")
axes[0, 0].set_title('Age Distribution')
axes[0, 0].set_xlabel('Age')
axes[0, 0].set_ylabel('Count')
axes[0, 0].legend()

# Income Band Pie
income_counts = df['Income Band'].value_counts()
colors_pie = ['#e74c3c', '#f39c12', '#2ecc71']
axes[0, 1].pie(income_counts.values, labels=income_counts.index, autopct='%1.1f%%',
               colors=colors_pie, startangle=90, textprops={'fontsize': 10})
axes[0, 1].set_title('Income Band Distribution')

# Top 10 Nationalities
top_nat = df['Nationality'].value_counts().head(10)
axes[1, 0].barh(top_nat.index, top_nat.values, color='#9b59b6', edgecolor='white')
axes[1, 0].set_title('Top 10 Nationalities')
axes[1, 0].set_xlabel('Number of Customers')
axes[1, 0].invert_yaxis()

# Loyalty Tier Distribution
loyalty_order = ['Jade', 'Silver', 'Gold', 'Platinum']
loyalty_counts = df['Loyalty Classification'].value_counts().reindex(loyalty_order)
colors_loyalty = ['#1abc9c', '#95a5a6', '#f1c40f', '#8e44ad']
axes[1, 1].bar(loyalty_counts.index, loyalty_counts.values, color=colors_loyalty, edgecolor='white')
axes[1, 1].set_title('Loyalty Tier Distribution')
axes[1, 1].set_ylabel('Count')

plt.tight_layout()
plt.savefig('../images/01_demographics_overview.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 01_demographics_overview.png")

# ============================================================
# 4. VISUALIZATION 2: INCOME & FINANCIAL ANALYSIS
# ============================================================

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Financial Behavior Analysis', fontsize=16, fontweight='bold', y=1.02)

# Income Distribution (KDE)
df['Estimated Income'].plot(kind='kde', ax=axes[0, 0], color='#2c3e50', linewidth=2)
axes[0, 0].fill_between(df['Estimated Income'].plot(kind='kde').get_lines()[0].get_xdata(),
                         df['Estimated Income'].plot(kind='kde').get_lines()[0].get_ydata(),
                         alpha=0.3, color='#3498db')
axes[0, 0].set_title('Income Distribution (KDE)')
axes[0, 0].set_xlabel('Estimated Income ($)')

# Deposits by Income Band (Box Plot)
df.boxplot(column='Bank Deposits', by='Income Band', ax=axes[0, 1])
axes[0, 1].set_title('Bank Deposits by Income Band')
axes[0, 1].set_xlabel('Income Band')
axes[0, 1].set_ylabel('Bank Deposits ($)')
plt.sca(axes[0, 1])
plt.xticks(rotation=15)

# Savings vs Checking (Scatter)
axes[1, 0].scatter(df['Saving Accounts'], df['Checking Accounts'],
                   alpha=0.3, c=df['Estimated Income'], cmap='viridis', s=15)
axes[1, 0].set_title('Savings vs Checking Accounts')
axes[1, 0].set_xlabel('Saving Accounts ($)')
axes[1, 0].set_ylabel('Checking Accounts ($)')

# Average Deposits by Loyalty Tier
loyalty_deposits = df.groupby('Loyalty Classification')['Bank Deposits'].mean().reindex(loyalty_order)
axes[1, 1].bar(loyalty_deposits.index, loyalty_deposits.values,
               color=colors_loyalty, edgecolor='white')
axes[1, 1].set_title('Avg Bank Deposits by Loyalty Tier')
axes[1, 1].set_ylabel('Average Deposits ($)')
for i, v in enumerate(loyalty_deposits.values):
    axes[1, 1].text(i, v + 5000, f'${v:,.0f}', ha='center', fontsize=9, fontweight='bold')

plt.tight_layout()
plt.savefig('../images/02_financial_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 02_financial_analysis.png")

# ============================================================
# 5. VISUALIZATION 3: CORRELATION HEATMAP
# ============================================================

numerical_cols = ['Age', 'Estimated Income', 'Superannuation Savings',
                  'Amount of Credit Cards', 'Credit Card Balance', 'Bank Loans',
                  'Bank Deposits', 'Checking Accounts', 'Saving Accounts',
                  'Foreign Currency Account', 'Business Lending', 'Properties Owned',
                  'Risk Weighting']

fig, ax = plt.subplots(figsize=(14, 10))
corr_matrix = df[numerical_cols].corr()
mask = np.triu(np.ones_like(corr_matrix, dtype=bool))

sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
            center=0, vmin=-1, vmax=1, linewidths=0.5, ax=ax,
            annot_kws={'size': 9})
ax.set_title('Feature Correlation Matrix', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('../images/03_correlation_heatmap.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 03_correlation_heatmap.png")

# ============================================================
# 6. VISUALIZATION 4: RISK ANALYSIS
# ============================================================

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
fig.suptitle('Risk Assessment Analysis', fontsize=16, fontweight='bold', y=1.05)

# Risk Distribution
risk_counts = df['Risk Weighting'].value_counts().sort_index()
colors_risk = ['#2ecc71', '#27ae60', '#f39c12', '#e67e22', '#e74c3c']
axes[0].bar(risk_counts.index, risk_counts.values, color=colors_risk[:len(risk_counts)], edgecolor='white')
axes[0].set_title('Risk Level Distribution')
axes[0].set_xlabel('Risk Weighting')
axes[0].set_ylabel('Customer Count')

# Risk vs Income
risk_income = df.groupby('Risk Weighting')['Estimated Income'].mean()
axes[1].plot(risk_income.index, risk_income.values, 'o-', color='#e74c3c',
             linewidth=2, markersize=8)
axes[1].set_title('Avg Income by Risk Level')
axes[1].set_xlabel('Risk Weighting')
axes[1].set_ylabel('Average Income ($)')
axes[1].grid(True, alpha=0.3)

# Risk vs Loans
risk_loans = df.groupby('Risk Weighting')['Bank Loans'].mean()
axes[2].bar(risk_loans.index, risk_loans.values, color='#e74c3c', alpha=0.7, edgecolor='white')
axes[2].set_title('Avg Bank Loans by Risk Level')
axes[2].set_xlabel('Risk Weighting')
axes[2].set_ylabel('Average Loans ($)')

plt.tight_layout()
plt.savefig('../images/04_risk_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 04_risk_analysis.png")

# ============================================================
# 7. VISUALIZATION 5: PRODUCT ADOPTION & CROSS-SELL
# ============================================================

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Product Adoption & Cross-Sell Opportunities', fontsize=16, fontweight='bold', y=1.05)

# Product adoption rates
products = {
    'Credit Cards': (df['Amount of Credit Cards'] > 0).mean() * 100,
    'Bank Loans': (df['Bank Loans'] > 0).mean() * 100,
    'Foreign Currency': (df['Foreign Currency Account'] > 0).mean() * 100,
    'Business Lending': (df['Business Lending'] > 0).mean() * 100,
    'Savings Account': (df['Saving Accounts'] > 0).mean() * 100,
}

colors_products = ['#3498db', '#2ecc71', '#e74c3c', '#f39c12', '#9b59b6']
bars = axes[0].barh(list(products.keys()), list(products.values()),
                    color=colors_products, edgecolor='white')
axes[0].set_title('Product Adoption Rate (%)')
axes[0].set_xlabel('Adoption %')
for bar, val in zip(bars, products.values()):
    axes[0].text(val + 1, bar.get_y() + bar.get_height()/2, f'{val:.1f}%',
                va='center', fontweight='bold', fontsize=10)

# Product Count per Customer
product_count = (
    (df['Amount of Credit Cards'] > 0).astype(int) +
    (df['Bank Loans'] > 0).astype(int) +
    (df['Foreign Currency Account'] > 0).astype(int) +
    (df['Business Lending'] > 0).astype(int)
)
prod_dist = product_count.value_counts().sort_index()
axes[1].bar(prod_dist.index, prod_dist.values, color='#1abc9c', edgecolor='white')
axes[1].set_title('Products per Customer')
axes[1].set_xlabel('Number of Products')
axes[1].set_ylabel('Customer Count')

plt.tight_layout()
plt.savefig('../images/05_product_analysis.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 05_product_analysis.png")

# ============================================================
# 8. VISUALIZATION 6: CUSTOMER ACQUISITION TIMELINE
# ============================================================

fig, ax = plt.subplots(figsize=(12, 5))

yearly_acq = df.groupby('Join Year').agg(
    customers=('Client ID', 'count'),
    avg_income=('Estimated Income', 'mean')
).reset_index()

ax.bar(yearly_acq['Join Year'], yearly_acq['customers'], color='#3498db',
       alpha=0.7, edgecolor='white', label='New Customers')
ax2 = ax.twinx()
ax2.plot(yearly_acq['Join Year'], yearly_acq['avg_income'], 'o-', color='#e74c3c',
         linewidth=2, markersize=6, label='Avg Income')
ax.set_title('Customer Acquisition Trends Over Time', fontsize=14, fontweight='bold')
ax.set_xlabel('Year')
ax.set_ylabel('New Customers', color='#3498db')
ax2.set_ylabel('Average Income ($)', color='#e74c3c')
ax.legend(loc='upper left')
ax2.legend(loc='upper right')

plt.tight_layout()
plt.savefig('../images/06_acquisition_trends.png', dpi=150, bbox_inches='tight')
plt.show()
print("✅ Saved: 06_acquisition_trends.png")

# ============================================================
# 9. KEY METRICS SUMMARY (for README)
# ============================================================

print("\n" + "="*60)
print("KEY BUSINESS METRICS")
print("="*60)
print(f"Total Customers: {len(df):,}")
print(f"Nationalities Served: {df['Nationality'].nunique()}")
print(f"Avg Customer Age: {df['Age'].mean():.0f} years")
print(f"Avg Income: ${df['Estimated Income'].mean():,.2f}")
print(f"Total Deposits: ${df['Bank Deposits'].sum():,.2f}")
print(f"Total Loans: ${df['Bank Loans'].sum():,.2f}")
print(f"Avg Risk Score: {df['Risk Weighting'].mean():.2f}")
print(f"High-Value Customers (>300K income): {(df['Estimated Income'] > 300000).sum()}")
print(f"Customer with 3+ Products: {(product_count >= 3).sum()}")
print("="*60)
