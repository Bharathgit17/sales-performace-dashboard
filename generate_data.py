import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n = 5000

regions = ['South', 'North', 'East', 'West', 'Central']
states = {
    'South': ['Karnataka', 'Tamil Nadu', 'Kerala', 'Andhra Pradesh', 'Telangana'],
    'North': ['Delhi', 'Punjab', 'Haryana', 'Uttar Pradesh', 'Rajasthan'],
    'East': ['West Bengal', 'Odisha', 'Bihar', 'Jharkhand'],
    'West': ['Maharashtra', 'Gujarat', 'Goa', 'Madhya Pradesh'],
    'Central': ['Chhattisgarh', 'Madhya Pradesh', 'Uttar Pradesh']
}
cities = {
    'Karnataka': ['Bangalore', 'Mysore', 'Mangalore'],
    'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai'],
    'Kerala': ['Kochi', 'Trivandrum'],
    'Andhra Pradesh': ['Vijayawada', 'Visakhapatnam'],
    'Telangana': ['Hyderabad', 'Warangal'],
    'Delhi': ['New Delhi'],
    'Punjab': ['Ludhiana', 'Amritsar'],
    'Haryana': ['Gurugram', 'Faridabad'],
    'Uttar Pradesh': ['Lucknow', 'Noida', 'Kanpur'],
    'Rajasthan': ['Jaipur', 'Udaipur'],
    'West Bengal': ['Kolkata', 'Howrah'],
    'Odisha': ['Bhubaneswar'],
    'Bihar': ['Patna'],
    'Jharkhand': ['Ranchi'],
    'Maharashtra': ['Mumbai', 'Pune', 'Nagpur'],
    'Gujarat': ['Ahmedabad', 'Surat'],
    'Goa': ['Panaji'],
    'Madhya Pradesh': ['Bhopal', 'Indore'],
    'Chhattisgarh': ['Raipur']
}

categories = {
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Furnishings'],
    'Office Supplies': ['Binders', 'Paper', 'Storage', 'Art', 'Labels'],
    'Technology': ['Phones', 'Machines', 'Accessories', 'Copiers']
}

segments = ['Consumer', 'Corporate', 'Home Office']
ship_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']

products_catalog = {
    'Chairs': ['Executive Chair', 'Mesh Office Chair', 'Recliner', 'Bar Stool'],
    'Tables': ['Conference Table', 'Study Table', 'Coffee Table', 'Folding Table'],
    'Bookcases': ['5-Shelf Bookcase', 'Corner Bookcase'],
    'Furnishings': ['Desk Lamp', 'Wall Clock', 'Cushions'],
    'Binders': ['Ring Binder', 'View Binder'],
    'Paper': ['A4 Paper Ream', 'Sticky Notes'],
    'Storage': ['File Cabinet', 'Storage Box'],
    'Art': ['Sketch Pad', 'Marker Set'],
    'Labels': ['Address Labels', 'Shipping Labels'],
    'Phones': ['Smartphone X', 'Landline Phone'],
    'Machines': ['Laminator', 'Label Maker'],
    'Accessories': ['USB Cable', 'Mouse', 'Keyboard'],
    'Copiers': ['Desktop Copier', 'All-in-One Printer']
}

start_date = datetime(2023, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(1, n + 1):
    region = np.random.choice(regions, p=[0.28, 0.22, 0.18, 0.22, 0.10])
    state = np.random.choice(states[region])
    city = np.random.choice(cities[state])
    category = np.random.choice(list(categories.keys()), p=[0.25, 0.45, 0.30])
    sub_category = np.random.choice(categories[category])
    product = np.random.choice(products_catalog[sub_category])
    order_date = start_date + timedelta(days=int(np.random.randint(0, date_range_days)))
    ship_days = np.random.choice([1, 2, 3, 4, 5, 7], p=[0.15, 0.25, 0.25, 0.15, 0.1, 0.1])
    ship_date = order_date + timedelta(days=int(ship_days))
    quantity = np.random.randint(1, 10)

    base_price = {
        'Furniture': np.random.uniform(80, 900),
        'Office Supplies': np.random.uniform(5, 120),
        'Technology': np.random.uniform(50, 1500)
    }[category]

    sales = round(base_price * quantity, 2)
    discount = np.random.choice([0, 0.1, 0.15, 0.2, 0.3, 0.4], p=[0.35, 0.2, 0.15, 0.15, 0.1, 0.05])
    margin_rate = np.random.uniform(0.05, 0.35) - discount * 0.5
    profit = round(sales * margin_rate, 2)

    rows.append({
        'Order ID': f'ORD-{10000 + i}',
        'Order Date': order_date.strftime('%Y-%m-%d'),
        'Ship Date': ship_date.strftime('%Y-%m-%d'),
        'Ship Mode': np.random.choice(ship_modes, p=[0.55, 0.2, 0.15, 0.1]),
        'Customer Segment': np.random.choice(segments, p=[0.5, 0.3, 0.2]),
        'Region': region,
        'State': state,
        'City': city,
        'Category': category,
        'Sub-Category': sub_category,
        'Product Name': product,
        'Quantity': quantity,
        'Discount': discount,
        'Sales': sales,
        'Profit': profit
    })

df = pd.DataFrame(rows)
df.to_csv('/home/claude/sales_dashboard/sales_data.csv', index=False)
print(df.shape)
print(df.head())
print(f"Total Sales: {df['Sales'].sum():,.2f}")
print(f"Total Profit: {df['Profit'].sum():,.2f}")
