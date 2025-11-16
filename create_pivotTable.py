import pandas as pd
import numpy as np

# Load the data
file_path = 'sales_data_sample.csv'
df = pd.read_csv(file_path, encoding='ISO-8859-1')

# Create the Sales Summary Pivot Table
# Rows: Product Line, Columns: Year, Values: Sum of Sales
sales_pivot = df.pivot_table(
    index='PRODUCTLINE',
    columns='YEAR_ID',
    values='SALES',
    aggfunc='sum',
    fill_value=0, # Replace missing sales with 0
    margins=True,  # Add row/column totals
    margins_name='Grand Total'
)

# Rename columns and index for cleaner output
sales_pivot.columns = sales_pivot.columns.astype(str)
sales_pivot = sales_pivot.rename_axis(columns=None)
sales_pivot = sales_pivot.rename_axis(index='Product Line')

# Save the Pivot Table data to a CSV file
pivot_filename = 'Sales_Summary_Pivot_Table.csv'
sales_pivot.to_csv(pivot_filename)

print("--- Sales Summary Pivot Table (Data Head) ---")
print(sales_pivot.head())
print(f"Pivot Table data exported to: {pivot_filename}")