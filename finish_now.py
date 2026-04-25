import pandas as pd
import os

# 1. Read the data
print("Reading sales_data.csv...")
df = pd.read_csv("data/sales_data.csv")

# 2. CLEAN COLUMN NAMES (The Magic Fix)
# This removes hidden spaces and makes everything easier to work with
df.columns = df.columns.str.strip()

print(f"Columns found: {list(df.columns)}")

# 3. Calculate Revenue per Item Type
# We use the cleaned column names here
try:
    summary = df.groupby('Item Type')['Total Revenue'].sum().sort_values(ascending=False).reset_index()

    # 4. Format as a clean table
    table_text = "--- SALES SUMMARY TABLE ---\n"
    # Adding comma formatting for the big numbers
    summary['Total Revenue'] = summary['Total Revenue'].map('{:,.2f}'.format)
    table_text += summary.to_string(index=False)

    # 5. Print and Save
    print("\n" + table_text)

    summary_path = "data/summary.txt"
    with open(summary_path, "w") as f:
        f.write(table_text)

    print(f"\n✅ Success! Summary saved to {summary_path}")

except KeyError as e:
    print(f"\n❌ Error: Could not find column {e}. Check the list of columns above!")