

df = pd.read_csv("supermarket_sales.csv")

print("\nFirst Five Rows:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)


# STEP 3: Data Cleaning

df = df.drop_duplicates()

df.columns = df.columns.str.strip()

df['Date'] = pd.to_datetime(
    df['Date'], errors='coerce'
)

df = df.dropna(subset=['Date', 'Total'])

print("\nData Cleaning Completed!")


# STEP 4: Overall Sales Analysis

total_sales = df['Total'].sum()
average_sales = df['Total'].mean()
total_transactions = df['Invoice ID'].nunique()

print("\n========== OVERALL SALES ==========")

print("Total Sales:", round(total_sales, 2))
print("Average Sales:", round(average_sales, 2))
print("Total Transactions:", total_transactions)


# STEP 5: Monthly Sales Analysis

df['Month'] = df['Date'].dt.month

monthly_sales = df.groupby('Month')['Total'].sum()

print("\nMonthly Sales:")
print(monthly_sales)

monthly_sales.plot(
    kind='line',
    marker='o',
    figsize=(10, 5)
)

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid()
plt.show()


# STEP 6: Category Analysis

category_sales = df.groupby(
    'Product line'
)['Total'].sum()

print("\nCategory Wise Sales:")
print(category_sales)

print("Best Category:", category_sales.idxmax())
print("Lowest Category:", category_sales.idxmin())

category_sales.plot(
    kind='bar',
    figsize=(10, 5),
    color='skyblue'
)

plt.title("Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# STEP 7: Branch Performance Analysis

branch_sales = df.groupby(
    'Branch'
)['Total'].sum()

print("\nBranch Wise Sales:")
print(branch_sales)

print("Best Branch:", branch_sales.idxmax())
print("Lowest Branch:", branch_sales.idxmin())

branch_sales.plot(
    kind='bar',
    color='orange',
    figsize=(8, 5)
)

plt.title("Branch Performance Analysis")
plt.xlabel("Branch")
plt.ylabel("Total Sales")
plt.show()


# STEP 8: Weekday Sales Analysis

df['Weekday'] = df['Date'].dt.day_name()

weekday_sales = df.groupby(
    'Weekday'
)['Total'].sum()

print("\nWeekday Sales:")
print(weekday_sales)

weekday_sales.plot(
    kind='bar',
    color='green',
    figsize=(9, 5)
)

plt.title("Sales by Weekday")
plt.xlabel("Weekday")
plt.ylabel("Total Sales")
plt.show()


# STEP 9: Average Transaction Analysis

transaction_value = df.groupby(
    'Invoice ID'
)['Total'].sum()

print("\nAverage Transaction Value:")
print(round(transaction_value.mean(), 2))

category_average = df.groupby(
    'Product line'
)['Total'].mean()

print("\nCategory Average Sales:")
print(category_average)

branch_average = df.groupby(
    'Branch'
)['Total'].mean()

print("\nBranch Average Sales:")
print(branch_average)


# STEP 10: Quantity and Sales Analysis

correlation = df[
    ['Quantity', 'Total', 'Unit price']
].corr()

print("\nCorrelation Analysis:")
print(correlation)

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Sales Correlation Heatmap")
plt.show()


# STEP 11: Customer Analysis

customer_sales = df.groupby(
    'Customer type'
)['Total'].agg(['sum', 'mean', 'count'])

print("\nCustomer Type Analysis:")
print(customer_sales)

customer_sales['sum'].plot(
    kind='bar',
    color='teal',
    figsize=(8, 5)
)

plt.title("Sales by Customer Type")
plt.xlabel("Customer Type")
plt.ylabel("Total Sales")
plt.show()


# STEP 12: Gender Analysis

gender_sales = df.groupby(
    'Gender'
)['Total'].sum()

print("\nGender Wise Sales:")
print(gender_sales)


# STEP 13: Business Recommendations

print("\n========== BUSINESS RECOMMENDATIONS ==========")

print("Best Selling Category:", category_sales.idxmax())

print("Lowest Selling Category:", category_sales.idxmin())

print("Best Performing Branch:", branch_sales.idxmax())

print("Lowest Performing Branch:", branch_sales.idxmin())

print("Strongest Sales Day:", weekday_sales.idxmax())

print("\n1. Maintain stock of popular products.")
print("2. Improve customer loyalty programmes.")
print("3. Improve product quality.")
print("4. Use targeted marketing campaigns.")
print("5. Improve weaker branch performance.")


# STEP 14: Final Dashboard

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Overall Sales
axes[0, 0].bar(
    ['Total Sales'],
    [total_sales]
)
axes[0, 0].set_title("Overall Sales")

# Category Sales
category_sales.plot(
    kind='bar',
    ax=axes[0, 1]
)
axes[0, 1].set_title("Category Sales")
axes[0, 1].tick_params(axis='x', rotation=45)

# Branch Sales
branch_sales.plot(
    kind='bar',
    ax=axes[1, 0]
)
axes[1, 0].set_title("Branch Sales")

# Monthly Sales
monthly_sales.plot(
    kind='line',
    marker='o',
    ax=axes[1, 1]
)
axes[1, 1].set_title("Monthly Sales")

plt.tight_layout()
plt.show()


# STEP 15: Save Analysed Dataset

df.to_csv(
    "Retail_Store_Sales_Analysis.csv",
    index=False
)

print("\nProject Completed Successfully!")
print("Analysed dataset saved successfully!")