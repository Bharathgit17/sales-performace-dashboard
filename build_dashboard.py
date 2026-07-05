import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.utils import get_column_letter
from openpyxl.utils.dataframe import dataframe_to_rows

df = pd.read_csv('/home/claude/sales_dashboard/sales_data.csv')
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Month'] = df['Order Date'].dt.to_period('M').astype(str)

wb = Workbook()

NAVY = '1F2937'
ACCENT = '2563EB'
LIGHT = 'EFF6FF'
FONT = 'Arial'

header_font = Font(name=FONT, bold=True, color='FFFFFF', size=11)
header_fill = PatternFill('solid', start_color=ACCENT)
title_font = Font(name=FONT, bold=True, size=16, color=NAVY)
kpi_label_font = Font(name=FONT, size=10, color='6B7280')
kpi_value_font = Font(name=FONT, bold=True, size=20, color=NAVY)
thin = Side(style='thin', color='D1D5DB')
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# ---------------- Raw Data sheet ----------------
raw = wb.active
raw.title = 'Raw Data'
for r in dataframe_to_rows(df.drop(columns=['Month']), index=False, header=True):
    raw.append(r)
for c in range(1, raw.max_column + 1):
    cell = raw.cell(row=1, column=c)
    cell.font = header_font
    cell.fill = header_fill
    raw.column_dimensions[get_column_letter(c)].width = 14
raw.freeze_panes = 'A2'

n_rows = df.shape[0] + 1  # including header, data rows 2..n_rows

# ---------------- Summary (pivot-like) sheet ----------------
summary = wb.create_sheet('Summary Tables')

def write_table(ws, start_row, title, headers, data_rows):
    ws.cell(row=start_row, column=1, value=title).font = Font(name=FONT, bold=True, size=12, color=NAVY)
    hr = start_row + 1
    for j, h in enumerate(headers, start=1):
        cell = ws.cell(row=hr, column=j, value=h)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = border
    for i, row in enumerate(data_rows, start=1):
        for j, val in enumerate(row, start=1):
            cell = ws.cell(row=hr + i, column=j, value=val)
            cell.border = border
            if isinstance(val, float):
                cell.number_format = '#,##0'
    return hr, hr + len(data_rows)  # header row, last data row

# Region summary
region_g = df.groupby('Region').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum'), Orders=('Order ID', 'count')).reset_index()
region_g = region_g.sort_values('Sales', ascending=False)
r_hdr, r_end = write_table(summary, 1, 'Sales by Region', ['Region', 'Sales', 'Profit', 'Orders'],
                            region_g.values.tolist())

# Category summary
cat_g = df.groupby('Category').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum'), Orders=('Order ID', 'count')).reset_index()
cat_g = cat_g.sort_values('Sales', ascending=False)
c_start = r_end + 3
c_hdr, c_end = write_table(summary, c_start, 'Sales by Category', ['Category', 'Sales', 'Profit', 'Orders'],
                            cat_g.values.tolist())

# Monthly trend
month_g = df.groupby('Month').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum')).reset_index()
m_start = c_end + 3
m_hdr, m_end = write_table(summary, m_start, 'Monthly Sales Trend', ['Month', 'Sales', 'Profit'],
                            month_g.values.tolist())

# Top 10 products
prod_g = df.groupby('Product Name').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum'), Quantity=('Quantity', 'sum')).reset_index()
prod_g = prod_g.sort_values('Sales', ascending=False).head(10)
p_start = m_end + 3
p_hdr, p_end = write_table(summary, p_start, 'Top 10 Products by Sales', ['Product Name', 'Sales', 'Profit', 'Quantity'],
                            prod_g.values.tolist())

# Segment summary
seg_g = df.groupby('Customer Segment').agg(Sales=('Sales', 'sum'), Profit=('Profit', 'sum'), Orders=('Order ID', 'count')).reset_index()
seg_g = seg_g.sort_values('Sales', ascending=False)
s_start = p_end + 3
s_hdr, s_end = write_table(summary, s_start, 'Sales by Customer Segment', ['Segment', 'Sales', 'Profit', 'Orders'],
                            seg_g.values.tolist())

for col, w in zip('ABCD', [22, 14, 14, 12]):
    summary.column_dimensions[col].width = w

# ---------------- Dashboard sheet ----------------
dash = wb.create_sheet('Dashboard', 0)
dash.sheet_view.showGridLines = False

dash['B2'] = 'Retail Sales Performance Dashboard'
dash['B2'].font = title_font
dash.merge_cells('B2:J2')
dash['B3'] = 'Jan 2023 – Dec 2025  |  Synthetic retail dataset, 5,000 orders'
dash['B3'].font = Font(name=FONT, italic=True, size=10, color='6B7280')
dash.merge_cells('B3:J3')

# KPI cards
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df.shape[0]
avg_order = total_sales / total_orders
profit_margin = total_profit / total_sales

kpis = [
    ('Total Sales', f"=SUM('Raw Data'!N2:N{n_rows})", '"₹"#,##0'),
    ('Total Profit', f"=SUM('Raw Data'!O2:O{n_rows})", '"₹"#,##0'),
    ('Total Orders', f"=COUNTA('Raw Data'!A2:A{n_rows})", '#,##0'),
    ('Avg Order Value', None, '"₹"#,##0'),
    ('Profit Margin', None, '0.0%'),
]

kpi_cols = ['B', 'D', 'F', 'H', 'J']
for i, (label, formula, fmt) in enumerate(kpis):
    col = kpi_cols[i]
    r = 5
    dash[f'{col}{r}'] = label
    dash[f'{col}{r}'].font = kpi_label_font
    dash.merge_cells(f'{col}{r}:{col}{r+1}')
    val_row = r + 2
    if label == 'Avg Order Value':
        dash[f'{col}{val_row}'] = f'=B7/F7'
    elif label == 'Profit Margin':
        dash[f'{col}{val_row}'] = f'=D7/B7'
    else:
        dash[f'{col}{val_row}'] = formula
    dash[f'{col}{val_row}'].font = kpi_value_font
    dash[f'{col}{val_row}'].number_format = fmt
    dash.merge_cells(f'{col}{val_row}:{col}{val_row+1}')
    for rr in range(r, val_row + 2):
        for cc in [col]:
            dash[f'{cc}{rr}'].fill = PatternFill('solid', start_color=LIGHT)

dash.row_dimensions[9].height = 10

# Charts pulling from Summary Tables
bar1 = BarChart()
bar1.title = 'Sales by Region'
bar1.style = 10
bar1.y_axis.title = 'Sales'
data = Reference(summary, min_col=2, min_row=r_hdr, max_row=r_end)
cats = Reference(summary, min_col=1, min_row=r_hdr + 1, max_row=r_end)
bar1.add_data(data, titles_from_data=True)
bar1.set_categories(cats)
bar1.width, bar1.height = 15, 9
dash.add_chart(bar1, 'B11')

pie1 = PieChart()
pie1.title = 'Sales by Category'
data = Reference(summary, min_col=2, min_row=c_hdr, max_row=c_end)
cats = Reference(summary, min_col=1, min_row=c_hdr + 1, max_row=c_end)
pie1.add_data(data, titles_from_data=True)
pie1.set_categories(cats)
pie1.width, pie1.height = 15, 9
dash.add_chart(pie1, 'F11')

line1 = LineChart()
line1.title = 'Monthly Sales Trend'
line1.y_axis.title = 'Sales'
data = Reference(summary, min_col=2, min_row=m_hdr, max_row=m_end)
cats = Reference(summary, min_col=1, min_row=m_hdr + 1, max_row=m_end)
line1.add_data(data, titles_from_data=True)
line1.set_categories(cats)
line1.width, line1.height = 30, 9
dash.add_chart(line1, 'B29')

bar2 = BarChart()
bar2.type = 'bar'
bar2.title = 'Top 10 Products by Sales'
data = Reference(summary, min_col=2, min_row=p_hdr, max_row=p_end)
cats = Reference(summary, min_col=1, min_row=p_hdr + 1, max_row=p_end)
bar2.add_data(data, titles_from_data=True)
bar2.set_categories(cats)
bar2.width, bar2.height = 15, 12
dash.add_chart(bar2, 'B47')

pie2 = PieChart()
pie2.title = 'Sales by Customer Segment'
data = Reference(summary, min_col=2, min_row=s_hdr, max_row=s_end)
cats = Reference(summary, min_col=1, min_row=s_hdr + 1, max_row=s_end)
pie2.add_data(data, titles_from_data=True)
pie2.set_categories(cats)
pie2.width, pie2.height = 15, 12
dash.add_chart(pie2, 'F47')

for col, w in zip('ABCDEFGHIJ', [3, 14, 3, 14, 3, 14, 3, 14, 3, 14]):
    dash.column_dimensions[col].width = w

wb.save('/home/claude/sales_dashboard/Sales_Performance_Dashboard.xlsx')
print('saved')
