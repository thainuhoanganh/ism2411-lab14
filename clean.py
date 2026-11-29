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
df.columns = df.columns.str.lower().str.replace(' ', ' _ ')
print(list(df.columns))