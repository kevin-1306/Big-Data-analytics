import pandas as pd
import numpy as np

# Generate sample raw data
np.random.seed(42)
num_rows = 1000000
products = ['Laptop', 'Smartphone', 'Headphones', 'Keyboard']
dates = pd.date_range(start='2020-01-01', periods=num_rows, freq='s')[:num_rows]
raw_df = pd.DataFrame({
    'date': dates,
    'product': np.random.choice(products, num_rows),
    'stock_change': np.random.randint(-50, 100, num_rows)  # Positive for additions, negative for sales
})

# Calculate daily ending stock: cumulative sum per product per day
raw_df['date_day'] = raw_df['date'].dt.date
# Group by product and day, sum changes
daily_changes = raw_df.groupby(['product', 'date_day'])['stock_change'].sum().reset_index(name='daily_change')

# To get ending stock, we need cumulative sums per product
daily_changes = daily_changes.sort_values(['product', 'date_day'])
daily_changes['ending_stock'] = daily_changes.groupby('product')['daily_change'].cumsum()

# Assume initial stock of 1000 for each product
initial_stock = 1000
daily_changes['ending_stock'] += initial_stock

# Ensure non-negative stock
daily_changes['ending_stock'] = daily_changes['ending_stock'].clip(lower=0)

# Save aggregated data
aggregated_df = daily_changes[['date_day', 'product', 'ending_stock', 'daily_change']]
aggregated_df.to_csv('aggregated_inventory.csv', index=False)
print("Aggregated data saved to 'aggregated_inventory.csv'")