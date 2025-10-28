import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Load the dataset
data = pd.read_csv("../archive/retail_sales_dataset.csv")
data['Date'] = pd.to_datetime(data['Date'])

# Step 2: Prepare the data
category_sales = data.groupby('Product Category')['Total Amount'].sum()
monthly_sales = data.resample('ME', on='Date')['Total Amount'].sum()

# Step 3: Plot three graphs side by side
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Graph 1 - Total sales by category
axes[0].bar(category_sales.index, category_sales.values, color='skyblue')
axes[0].set_title('Total Sales by Product Category')
axes[0].set_xlabel('Product Category')
axes[0].set_ylabel('Total Amount')

# Graph 2 - Monthly sales trend (green)
axes[1].plot(monthly_sales.index, monthly_sales.values, marker='o', color='green')
axes[1].set_title('Monthly Sales Trend (Green)')
axes[1].set_xlabel('Month')
axes[1].set_ylabel('Total Amount')
axes[1].grid(True)

# Graph 3 - Monthly sales trend (orange)
axes[2].plot(monthly_sales.index, monthly_sales.values, marker='o', color='orange')
axes[2].set_title('Monthly Sales Trend (Orange)')
axes[2].set_xlabel('Month')
axes[2].set_ylabel('Total Amount')
axes[2].grid(True)

plt.tight_layout()
plt.show()

# Step 4: Predict future sales for next 6 months
avg_growth = monthly_sales.pct_change().mean()
last_month_sales = monthly_sales.iloc[-1]

future_months = pd.date_range(monthly_sales.index[-1] + pd.DateOffset(months=1), periods=6, freq='M')
future_sales = [last_month_sales * ((1 + avg_growth) ** i) for i in range(1, 7)]

forecast = pd.DataFrame({'Month': future_months, 'Predicted Sales': future_sales})
print("\nFuture Sales Forecast (Next 6 Months):")
print(forecast)
