# DAX Measures — Sales Performance Dashboard

Import `sales_data.csv` into Power BI (Get Data → Text/CSV), then create these measures
in a new Measures table (Modeling → New Measure).

```DAX
Total Sales = SUM('sales_data'[Sales])

Total Profit = SUM('sales_data'[Profit])

Total Orders = DISTINCTCOUNT('sales_data'[Order ID])

Avg Order Value = DIVIDE([Total Sales], [Total Orders])

Profit Margin % = DIVIDE([Total Profit], [Total Sales])

Total Quantity = SUM('sales_data'[Quantity])

Sales LY = CALCULATE([Total Sales], SAMEPERIODLASTYEAR('sales_data'[Order Date]))

Sales YoY % = DIVIDE([Total Sales] - [Sales LY], [Sales LY])

Top Product Sales = 
CALCULATE(
    [Total Sales],
    TOPN(1, VALUES('sales_data'[Product Name]), [Total Sales], DESC)
)
```

## Recommended visuals

| Visual | Fields |
|---|---|
| Card x5 | Total Sales, Total Profit, Total Orders, Avg Order Value, Profit Margin % |
| Bar chart | Region (axis) × Total Sales (value) |
| Pie/Donut | Category (legend) × Total Sales (value) |
| Line chart | Order Date (Month, axis) × Total Sales, Total Profit (values) |
| Horizontal bar | Product Name (axis, top 10 filter) × Total Sales (value) |
| Donut | Customer Segment (legend) × Total Sales (value) |
| Table/Matrix | Region × Category with Total Sales, Total Profit, Profit Margin % |
| Slicers | Region, Category, Customer Segment, Order Date (date range) |

## Build steps
1. Power BI Desktop → Get Data → Text/CSV → select `sales_data.csv`.
2. Transform Data: set `Order Date`/`Ship Date` as Date type, `Discount` as Percentage.
3. Modeling → New Measure → paste each DAX formula above.
4. Report view → build visuals per the table, using the measures instead of raw Sales/Profit columns where listed.
5. Format page: dark or light theme, consistent color per Region/Category, add title text box "Retail Sales Performance Dashboard".
6. Publish to Power BI Service (Home → Publish) if you want a shareable/live link — this requires a Power BI (Microsoft) account, free tier is enough for a personal workspace.
