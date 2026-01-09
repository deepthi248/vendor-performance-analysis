# Vendor Performance Analysis

## Executive Summary

This project analyzes a vendor portfolio of **$452M in sales** and **$321.9M in purchases** across **126 vendors** to identify margin optimization opportunities. Despite strong overall profitability (24.23% net margin, 89% vendor profitability), three structural inefficiencies prevent margin optimization:

- **Procurement Misalignment:** 74% price premium on small orders vs. bulk purchases
- **Logistics Cost Burden:** Freight costs (-0.83 correlation with profitability) eroding $452K annually
- **Vendor Concentration Risk:** 68% of sales dependent on top 10 vendors; 16.6% on single vendor

**Opportunity:** Combined optimization across all three areas could improve net margin by **1-2%, equivalent to $4.5M-$9M in additional annual profit**.

---

## Key Findings

### Vendor Performance
- **126 vendors** in portfolio; **89% profitable**
- Top 10 vendors contribute **68% of total sales** (concentration risk)
- **17 vendors (13%)** operate at a loss
- **107 vendors** carry unsold inventory; **3.14% of purchases** remain unsold

### Procurement Inefficiency
- Small orders incur **74% higher unit costs** than bulk purchases
- Bulk purchasing agreements with top 10 vendors could save X% of COGS within 90 days

### Logistics Impact
- Annual freight costs: **$1.64M** (0.51% of sales)
- Freight shows **-0.83 correlation** with vendor profitability (primary profit eroder)
- Reducing freight by 20% would improve net margin by ~0.1% (**$452K bottom-line profit**)

### Vendor Concentration
- Top vendor (Martignetti Companies) represents **16.6%** of all sales
- Loss of top 3 vendors would impact **$100M in purchases**
- Supply chain vulnerability creates operational risk

---

## Strategic Recommendations

### 1. Reduce Vendor Concentration Risk
- Develop secondary supplier relationships for top 3 vendors
- Target: Reduce top 10 vendor concentration from 68% to 55% within 12 months
- **Business Impact:** Improve supply chain resilience

### 2. Manage Loss-Making Vendors
- Conduct cost-benefit review of 17 loss-making vendors
- Either negotiate better pricing/terms or phase them out
- **Business Impact:** Eliminate negative margin sales

### 3. Optimize Bulk Purchasing Strategy
- Create bulk purchasing agreements with top 10 vendors
- Target: Reduce average unit cost by 15%
- **Business Impact:** Reduce procurement costs across portfolio

---

## Success Metrics

| Metric | Target | Timeline |
|--------|--------|----------|
| Reduce average unit cost | 15% | Ongoing |
| Reduce freight-to-sales ratio | 20% | Ongoing |
| Reduce top 10 vendor concentration | 68% → 55% | 12 months |
| Reduce unsold inventory | 3.14% → <2% | 6 months |

**Projected Outcome:** 58% net margin improvement within one year

---

## Methodology

### Data Transformation
- **Data Ingestion:** CSV files ingested into SQLite DB via Python
- **Data Cleaning:** Handled null values, negative values, incorrect formats
- **Data Summary:** Created vendor_summary, brand_summary, vendor_brand_summary tables

### Analysis Approach
- Descriptive statistics (Mean, Median, Mode, Percentiles)
- Correlation analysis to identify relationships
- Box charts and histograms for visualization
- Vendor categorization and performance ranking

### Key Data Tables
1. **Purchases:** Vendor purchase details
2. **Sales:** Sales data with pricing and quantities
3. **Purchase Prices:** Vendor pricing by volume
4. **Vendor Invoices:** Shipping, excise, and purchase costs

---

## Files & Structure

```
vendor-performance-analysis/
├── README.md
├── data/
│   ├── purchases.csv
│   ├── sales.csv
│   ├── purchase_prices.csv
│   └── vendor_invoices.csv
├── analysis/
│   ├── data_cleaning.py
│   ├── eda_analysis.py
│   └── vendor_analysis.sql
└── reports/
    └── vendor_performance_analysis.md
```

---

## Next Steps

1. **Immediate (90 days):** Implement bulk purchasing agreements with top 10 vendors
2. **Short-term (6 months):** Reduce unsold inventory to <2% through demand forecasting improvements
3. **Medium-term (12 months):** Develop secondary suppliers to reduce concentration risk from 68% to 55%
4. **Ongoing:** Monitor freight costs and optimize logistics strategy

---

## Contact & Questions

For questions about this analysis or methodology, please refer to the full Vendor Performance Analysis document.

---

**Analysis Date:** [Your Date]
**Data Period:** [Your Date Range]
**Status:** Complete
