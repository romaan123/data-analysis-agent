from backend import get_backend

backend = get_backend()

print("Step 1: Preparing sandbox...")

# Ensure directory exists in sandbox
backend.execute("mkdir -p /home/daytona/data")

print("Step 2: Uploading dataset...")

with open("data/sales_data.csv", "rb") as f:
    backend.upload_files([
        ("/home/daytona/data/sales_data.csv", f.read())
    ])

print("Step 3: Writing analysis script in sandbox...")

analysis_script = """
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/home/daytona/data/sales_data.csv')

print('\\n=== DATA PREVIEW ===')
print(df.head())

print('\\n=== SUMMARY STATISTICS ===')
print(df.describe())

print('\\n=== COLUMN INFO ===')
print(df.info())

plt.figure(figsize=(10,5))

# safe plotting (auto-select numeric column)
num_cols = df.select_dtypes(include='number').columns
if len(num_cols) >= 2:
    sns.barplot(x=df.index, y=df[num_cols[0]])
    plt.title('Data Analysis Plot')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('analysis.png')
    print('Plot saved as analysis.png')
else:
    print('Not enough numeric columns for plotting')
"""

backend.upload_files([
    ("/home/daytona/analysis.py", analysis_script.encode())
])

print("Step 4: Running analysis...")

result = backend.execute("python /home/daytona/analysis.py")

print(result)