import pandas as pd

# 1. Load the data
print("Loading data...")
df = pd.read_csv('sales_data.csv')

# 2. Remove Duplicates
# We drop rows that are exactly the same
df = df.drop_duplicates()

# 3. Fix Missing Values
# We fill the empty 'Amount' with the average of all other amounts
avg_amount = df['Amount'].mean()
df['Amount'] = df['Amount'].fillna(avg_amount)

# 4. Standardize Text
# Make all names "Title Case" (e.g., "Jane Smith")
df['CustomerName'] = df['CustomerName'].str.title()

# 5. Fix Dates
# Convert all crazy date formats into one standard YYYY-MM-DD
df['Date'] = pd.to_datetime(df['Date'], format='mixed')

# 6. Save the clean file
print("Saving cleaned data...")
df.to_csv('sales_data_CLEAN.csv', index=False)

print("Success! Data cleaned.")
print(df)