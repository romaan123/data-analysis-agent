import pandas as pd

# 1. Read the big file from your local folder
df = pd.read_csv('data/sales_data.csv')

# 2. Keep only the first 5 rows (super tiny to stay under the 6k limit)
small_df = df.head(5)

# 3. Overwrite the local file
small_df.to_csv('data/sales_data.csv', index=False)

print("Done! 'data/sales_data.csv' is now tiny.")