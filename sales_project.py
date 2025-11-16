import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# পেশাদার গ্রাফের জন্য একটি স্টাইল সেট করা
sns.set_theme(style="whitegrid")

# 1. ডেটা লোড করা
file_path = 'sales_data_sample.csv'
df = pd.read_csv(file_path, encoding='ISO-8859-1')

# 2. পণ্য লাইন অনুযায়ী বিক্রয় বিশ্লেষণ
product_sales = df.groupby('PRODUCTLINE')['SALES'].sum().sort_values(ascending=False).reset_index()

# 3. Product Line Sales চার্ট তৈরি ও সংরক্ষণ
plt.figure(figsize=(10, 6))
sns.barplot(
    x='SALES',
    y='PRODUCTLINE',
    data=product_sales,
    palette='viridis' # একটি সুন্দর কালার প্যালেট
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