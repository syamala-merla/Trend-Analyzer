import pandas as pd

# Load all CSV files
coursera = pd.read_csv("Coursera.csv")
edx = pd.read_csv("edx.csv")
skillshare = pd.read_csv("skillshare.csv")
udemy = pd.read_csv("Udemy.csv")

# Add platform name
coursera["platform"] = "Coursera"
edx["platform"] = "edX"
skillshare["platform"] = "Skillshare"
udemy["platform"] = "Udemy"

# Display column names for reference
print("Coursera Columns:", coursera.columns.tolist())
print("edX Columns:", edx.columns.tolist())
print("Skillshare Columns:", skillshare.columns.tolist())
print("Udemy Columns:", udemy.columns.tolist())

#  Choose only relevant columns (adjust if names differ in your CSVs)
common_columns = ["title", "subject", "rating", "students", "platform"]

# Try to match available columns
for df in [coursera, edx, skillshare, udemy]:
    for col in common_columns:
        if col not in df.columns:
            df[col] = None  # add missing columns if not present

# Combine all into one
combined = pd.concat([coursera[common_columns],
                      edx[common_columns],
                      skillshare[common_columns],
                      udemy[common_columns]],
                      ignore_index=True)

# Clean data
combined.dropna(subset=["title"], inplace=True)
combined.drop_duplicates(subset=["title", "platform"], inplace=True)

# Save merged dataset
combined.to_csv("all_courses.csv", index=False)

print("\n✅ Data cleaned and merged successfully!")
print("Shape of final dataset:", combined.shape)
print(combined.head())