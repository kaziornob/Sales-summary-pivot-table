import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('sales_data_sample.csv', encoding="ISO-8859-1")
total_sales = df['SALES'].sum()
# product_sales = df.groupby('PRODUCTLINE')['SALES'].sum()

# top_selling_product_line = product_sales.idxmax()
# maximum_sales = product_sales.max()

# territory_revenue = df.groupby('TERRITORY')['SALES'].sum()

# top_revenue_territory = territory_revenue.idxmax()
# maximum_revenue = territory_revenue.max()


# print("Result Display:")
# print(f"Top Selling Product Line: **{top_selling_product_line}**")
# print(f"Highest total sell: ${maximum_sales:,.2f}") 
# print("-----------------------")

# print("--- Highest teritory area ---")
# print(f"Top Revenue Territory: **{top_revenue_territory}**")
# print(f"highest Revenue: ${maximum_revenue:,.2f}")
# print("---------------------------------------------")
territory_revenue_series = df.groupby('TERRITORY')['SALES'].sum()
territory_revenue_df = territory_revenue_series.reset_index()
territory_revenue_df.columns = ['TERRITORY', 'TOTAL_SALES']

product_sales = df.groupby('PRODUCTLINE')['SALES'].sum().sort_values(ascending=False)
top_product_line = product_sales.index[0]
top_product_sales = product_sales.iloc[0]

territory_sales = df.groupby('TERRITORY')['SALES'].sum().sort_values(ascending=False)

if 'nan' in territory_sales.index:
    territory_sales = territory_sales.drop('nan')

top_territory = territory_sales.index[0] if not territory_sales.empty else "N/A"
top_territory_sales = territory_sales.iloc[0] if not territory_sales.empty else 0

print(f"1. Total Sales: ${total_sales:,.2f}")
print("-" * 50)
print(f"2. Top Product Line: '{top_product_line}'")
print(f"   Sells: ${top_product_sales:,.2f}")
print("-" * 50)
print(f"3. Top Territory: '{top_territory}'")
print(f"   Sells: ${top_territory_sales:,.2f}")
print("-" * 50)



# 3. Product Line Sales চার্ট তৈরি ও সংরক্ষণ
plt.figure(figsize=(10, 6))

sns.barplot(
    x='TERRITORY',
    y='TOTAL_SALES',
    data=territory_revenue_df, # Pass the new DataFrame
    palette='viridis'
)


# X-অক্ষকে মিলিয়ন (M) ফরম্যাটে দেখানোর জন্য ফাংশন
from matplotlib.ticker import FuncFormatter
def millions_formatter(x, pos):
    return f'${x/1e6:1.1f}M'
formatter = FuncFormatter(millions_formatter)
plt.gca().xaxis.set_major_formatter(formatter)

plt.title('Sales by Product Line (Top to Bottom)', fontsize=16, fontweight='bold')
plt.xlabel('Total Sales (USD)', fontsize=12)
plt.ylabel('Product Line', fontsize=12)
plt.tight_layout()
product_chart_filename = 'product_sales_chart.png'
plt.savefig(product_chart_filename)
plt.close()

# 4. অঞ্চল অনুযায়ী বিক্রয় বিশ্লেষণ
territory_sales = df.groupby('TERRITORY')['SALES'].sum().sort_values(ascending=False).reset_index()
# অনুপস্থিত (NaN) অঞ্চল বাদ দেওয়া
territory_sales = territory_sales.dropna(subset=['TERRITORY'])

# 5. Territory Sales চার্ট তৈরি ও সংরক্ষণ
plt.figure(figsize=(8, 5))
sns.barplot(
    x='SALES',
    y='TERRITORY',
    data=territory_sales,
    palette='magma' # অন্য একটি কালার প্যালেট
)

# X-অক্ষে মিলিয়ন (M) ফরম্যাট প্রয়োগ
plt.gca().xaxis.set_major_formatter(formatter)

plt.title('Sales by Territory (Top to Bottom)', fontsize=16, fontweight='bold')
plt.xlabel('Total Sales (USD)', fontsize=12)
plt.ylabel('Territory', fontsize=12)
plt.tight_layout()
territory_chart_filename = 'territory_sales_chart.png'
plt.savefig(territory_chart_filename)
plt.close()

print(f"Product Line Chart saved as: {product_chart_filename}")
print(f"Territory Chart saved as: {territory_chart_filename}")