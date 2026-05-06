import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os
try:
    df = pd.read_csv("sales_data.csv")
except FileNotFoundError:
    print("Error: File not found!")
    exit()
df.dropna(inplace=True)
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month
total_revenue = df['Total_Sales'].sum()
print("Total Revenue:", total_revenue)
top_products = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
print(top_products)
os.makedirs("screenshots", exist_ok=True)
top_products.plot(kind='bar')
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.savefig("screenshots/chart1.png")
plt.close()
monthly_sales = df.groupby('Month')['Total_Sales'].sum()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.savefig("screenshots/chart2.png")
plt.close()