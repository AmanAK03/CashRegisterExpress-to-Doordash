import pandas as pd

# Load the TSV file
file_path = "Inventory.tsv"
raw = pd.read_csv(file_path, delimiter="\t", header=None)

# Filter out information we need (row 10 = Name, row 11 = UPC, row 16 = Price, row 18 = Category)
filtered = raw[[10, 11, 16, 18]].copy()
filtered.columns = ["Name", "UPC", "Price", "Category"]

# Drop any rows that are missing data
filtered.dropna(subset=["Name", "UPC", "Price", "Category"], inplace=True)

# Convert Price to numeric
filtered["Price"] = pd.to_numeric(filtered["Price"], errors="coerce")

# Pick categories we want to include
allowed_categories = {"Beer", "BOX WINE", "L200&375", "MIX&RTD", "SODA 2.9", "SPA.WINE", "Vodka", "Whiskey", "WINE", "WINE4PK"}

# Filter Rows where price > 0 and category is in allowed list
final = filtered[(filtered["Price"] > 0) & (filtered["Category"].isin(allowed_categories))].reset_index(drop=True)

# Normalize categories
category_mapping = {
    "WINE": "Wine",
    "WINE4PK": "Wine",
    "SPA.WINE": "Wine",
    "BOX WINE": "Wine",
    "L200&375": "Liqueur",
    "SODA 2.9": "Soda"}

# Replace specific category names with normalized ones
final["Category"] = final["Category"].replace(category_mapping)

# Save the cleaned and normalized CSV
final.to_csv("final_inventory.csv", index=False)
print(f"Saved {len(final)} cleaned rows to final_inventory.csv.")
