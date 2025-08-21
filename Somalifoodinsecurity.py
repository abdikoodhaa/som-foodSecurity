import pandas as pd

# Load the data
df = pd.read_csv("ipcphase.csv")


# Show basic info
print("Initial shape:", df.shape)
print("\nColumn names:\n", df.columns)
print("\nMissing values per column:\n", df.isnull().sum())

# Drop completely empty columns or rows if any
df.dropna(axis=1, how='all', inplace=True)
df.dropna(axis=0, how='all', inplace=True)

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Display unique values in key columns
print("\nUnique values in 'phase' (if exists):", df['phase'].unique() if 'phase' in df.columns else "N/A")

# Convert date columns to datetime format
for col in df.columns:
    if 'date' in col or 'period' in col:
        try:
            df[col] = pd.to_datetime(df[col])
        except Exception as e:
            print(f"Could not convert {col} to datetime: {e}")

# Save cleaned file
df.to_csv("cleaned_somalia_food_insecurity.csv", index=False)
print("\nCleaned data saved as 'cleaned_somalia_food_insecurity.csv'")


i