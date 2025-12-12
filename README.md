# Automated Data Cleaning Pipeline (Python)

### Project Overview
Manual data cleaning is slow and error-prone. I built a Python script to automate the cleaning process for sales data, reducing processing time from hours to seconds.

### The Problem
The raw data contained:
*   Duplicate transactions
*   Inconsistent text formatting ("JANE SMITH" vs "Jane Smith")
*   Missing financial values
*   Mixed date formats ("Jan 5" vs "2023/01/01")

### The Solution
I used the **Pandas** library to build a reusable pipeline that:
1.  **Ingests** raw CSV files.
2.  **Deduplicates** records automatically.
3.  **Imputes** missing values using the column mean (to preserve data integrity).
4.  **Standardizes** date and text formats.
5.  **Exports** a clean, analysis-ready dataset.

### Code Snippet
```python
# Handling missing values by imputing the mean
avg_amount = df['Amount'].mean()
df['Amount'] = df['Amount'].fillna(avg_amount)
