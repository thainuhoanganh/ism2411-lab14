'''
1. 'Fill' is most ambiguous because mean imputation can skew the distribution. On real data, I would want to know why values are missing (e.g., logging error vs. zero-value order) and whether grouping by category or region gives a better estimate

2. Yes. Each comment explains the business reason behind the action, such as dropping missing IDs/dates since untraceable orders cannot be analyzed, and removing 9,999 quantities because they are placeholder errors

3. Beyond formatting errors, the dataset had 9,999 placeholder values in quantity_sold inflating the mean, alongside negative revenues representing legitimate customer returns that had to be kept
'''

import pandas as pd 

print('--- Exercise 1 ---')

df = pd.read_csv('data/messy_sales.csv')
df.info()
print(df.isnull().sum())
# 1. Column 'Unit Price" is dtype object because of '$' and ' , ' symbols, but should be float
# 2. Column 'Order Date' is dtype object due to mixed data formats and 'TBD' strings, but should be datetime64
# 3. Column 'Customer ID' has 7.54% missing (362/4,800 rows), 'Region' has 2.31% missing (111/4,800 rows), 
# and 'Quantity Sold' has 1.96% missing (94/4,800 rows)

print('--- Exercise 2 ---')

df.columns = df.columns.str.lower().str.replace(' ', '_')
print(list(df.columns))


print('--- Exercise 3 ---')

print(df.shape)
#Drop rows with missing essential identifiers (order_id, order_date') because orders without an ID or date cannot be tracked or analyzed over time
df= df.dropna(subset=['order_id', 'order_date'])
# Fill numeric columns with few missing values using the column mean to preserve valid sales records without distorting the overall average
df['quantity_sold']= df['quantity_sold'].fillna(df['quantity_sold'].mean())
print(df.shape)
print(df[['order_id', 'order_date', 'quantity_sold',]].isnull().sum())


print('--- Exercise 4 ---')

df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print(df['order_date'].isna().sum())

df['unit_price'] = df['unit_price'].str.replace('$', '' , regex = False).str.replace(',' , '', regex = False).astype(float)
df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)
print(df.dtypes)


print('--- Exercise 5 ---')

print(df.duplicated().sum())
df = df.drop_duplicates()
print(df.shape)


print('--- Exercise 6 ---')

print(df.describe())
# 1. Absurdly high max in quantity_sold (9,999) and revenue: This is a placeholder entry error rather than a real bulk order, pulling the mean far above the median.
# 2. Negative minimum in revenue: These represent legitimate customer returns/refunds where money went back to customers, so they are kept.

# Drop rows with quantity_sold == 9999 because they are placeholder errors, not real customer orders.
df = df[df["quantity_sold"] != 9999]


print('--- Exercise 7 ---')
df.to_csv('data/clean_sales.csv', index = False)

df_check = pd.read_csv('data/clean_sales.csv')
df_check.info()

df_clean = pd.read_csv('data/clean_sales.csv', parse_dates = ['order_date'])
df_clean.info()