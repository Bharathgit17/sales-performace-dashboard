# Sales Performance Dashboard

Retail sales analysis and dashboard project — Power BI / Excel.

## Overview
Synthetic retail transactions dataset (5,000 orders, Jan 2023–Dec 2025) across 5 regions,
3 product categories, and 3 customer segments. The project analyzes sales, profit, and
order trends and presents them through an interactive dashboard.

## Files
- `sales_data.csv` — raw transactional dataset (Order ID, Date, Region, Category, Sales, Profit, etc.)
- `Sales_Performance_Dashboard.xlsx` — Excel dashboard with KPI cards, pivot-style summary tables, and charts (Raw Data / Summary Tables / Dashboard sheets)
- `DAX_Measures.md` — DAX formulas and visual layout to rebuild the same dashboard in Power BI Desktop, plus steps to publish it for a live shareable link
- `generate_data.py` — script that generated the synthetic dataset
- `build_dashboard.py` — script that built the Excel workbook

## Key metrics
- Total Sales: ₹94.2L (~$113K)
- Total Profit: ₹12.97L (~$15.6K)
- 5,000 orders across South, North, East, West, Central regions
- Categories: Furniture, Office Supplies, Technology

## How to view
- **Excel**: open `Sales_Performance_Dashboard.xlsx` directly — no setup needed.
- **Power BI**: open Power BI Desktop, import `sales_data.csv`, follow `DAX_Measures.md` to add measures and visuals. Publish to Power BI Service for a live link.

## GitHub upload
```bash
git init
git add .
git commit -m "Sales performance dashboard project"
git branch -M main
git remote add origin https://github.com/<your-username>/sales-performance-dashboard.git
git push -u origin main
```
