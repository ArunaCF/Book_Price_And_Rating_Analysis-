
# -*- coding: utf-8 -*-
"""
BOOK PRICE AND RATING ANALYSIS
Project developed using Python, Pandas, Matplotlib and Seaborn.
"""

# --------------------------------------------------
# 1. IMPORT LIBRARIES
# --------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "books_data.csv"

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "books_data.csv not found. "
        "Keep the dataset in the same folder as this Python file."
    )

df = pd.read_csv(DATA_FILE)

print("\nFIRST 5 BOOK RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nMISSING VALUES:")
print(df.isnull().sum())

# --------------------------------------------------
# 3. DATA CLEANING
# --------------------------------------------------

cleaned_df = df.copy()

print("\nORIGINAL DATASET SHAPE:")
print(df.shape)

print("\nCLEANED DATASET SHAPE:")
print(cleaned_df.shape)

print("\nAVAILABLE COLUMN NAMES:")
print(df.columns.tolist())

# Convert price into numeric format

cleaned_df["Price"] = (
    cleaned_df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)

cleaned_df["Price"] = pd.to_numeric(
    cleaned_df["Price"],
    errors="coerce"
)

print("\nCLEANED PRICE:")
print(cleaned_df[["Price"]].head())

print("\nPRICE DATA TYPE:")
print(cleaned_df["Price"].dtype)

# Convert rating words into numerical values

rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

cleaned_df["Rating"] = (
    cleaned_df["Rating"]
    .astype(str)
    .str.strip()
    .str.title()
    .map(rating_mapping)
)

print("\nCLEANED RATINGS:")
print(cleaned_df[["Rating"]].head())

print("\nCLEANED DATASET:")
print(cleaned_df.head())

print("\nDATA TYPES:")
print(cleaned_df.dtypes)

print("\nMISSING VALUES:")
print(cleaned_df.isnull().sum())

# --------------------------------------------------
# 4. BASIC STATISTICAL ANALYSIS
# --------------------------------------------------

print("\nTOTAL NUMBER OF BOOKS:", len(cleaned_df))

print(
    "\nAVERAGE BOOK PRICE:",
    cleaned_df["Price"].mean()
)

print(
    "\nHIGHEST BOOK PRICE:",
    cleaned_df["Price"].max()
)

print(
    "\nLOWEST BOOK PRICE:",
    cleaned_df["Price"].min()
)

print(
    "\nAVERAGE BOOK RATING:",
    cleaned_df["Rating"].mean()
)

# Book availability

print("\nBOOK AVAILABILITY:")
print(cleaned_df["Availability"].value_counts())

# Statistical summary

print("\nSTATISTICAL SUMMARY:")
print(cleaned_df[["Price", "Rating"]].describe())

# --------------------------------------------------
# 5. DATA VISUALIZATION
# --------------------------------------------------

sns.set_theme(style="whitegrid")

print("\nVisualization libraries imported successfully!")

# Visualization 1: Distribution of Book Prices

plt.figure(figsize=(10, 5))

sns.histplot(
    data=cleaned_df,
    x="Price",
    bins=20,
    kde=True
)

plt.title("Distribution of Book Prices")
plt.xlabel("Book Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.show()

# Visualization 2: Distribution of Book Ratings

plt.figure(figsize=(8, 5))

sns.countplot(
    data=cleaned_df,
    x="Rating"
)

plt.title("Distribution of Book Ratings")
plt.xlabel("Book Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 6. TOP 10 MOST EXPENSIVE BOOKS
# --------------------------------------------------

top_10_expensive = cleaned_df.sort_values(
    by="Price",
    ascending=False
).head(10)

print("\nTOP 10 MOST EXPENSIVE BOOKS:")
print(top_10_expensive[["Book Title", "Price"]])

plt.figure(figsize=(12, 6))

sns.barplot(
    data=top_10_expensive,
    x="Price",
    y="Book Title"
)

plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 7. BOOK AVAILABILITY ANALYSIS
# --------------------------------------------------

availability_counts = cleaned_df[
    "Availability"
].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    availability_counts,
    labels=availability_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Book Availability Distribution")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 8. AVERAGE PRICE BY RATING
# --------------------------------------------------

rating_price = cleaned_df.groupby(
    "Rating"
)["Price"].mean()

print("\nAVERAGE BOOK PRICE BY RATING:")
print(rating_price)

plt.figure(figsize=(8, 5))

sns.barplot(
    x=rating_price.index,
    y=rating_price.values
)

plt.title("Average Book Price by Rating")
plt.xlabel("Book Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 9. SAVE CLEANED DATASET
# --------------------------------------------------

cleaned_file = BASE_DIR / "cleaned_books_data.csv"

cleaned_df.to_csv(
    cleaned_file,
    index=False
)

print("\nCleaned dataset saved successfully!")

# --------------------------------------------------
# 10. CREATE ANALYSIS SUMMARY
# --------------------------------------------------

summary = {
    "Total Books": len(cleaned_df),
    "Average Price": cleaned_df["Price"].mean(),
    "Highest Price": cleaned_df["Price"].max(),
    "Lowest Price": cleaned_df["Price"].min(),
    "Average Rating": cleaned_df["Rating"].mean()
}

summary_df = pd.DataFrame([summary])

print("\nANALYSIS SUMMARY:")
print(summary_df)

summary_file = BASE_DIR / "book_analysis_summary.csv"

summary_df.to_csv(
    summary_file,
    index=False
)

print("\nAnalysis summary saved successfully!")

# --------------------------------------------------
# 11. COMPLETE BOOK ANALYSIS REPORT
# --------------------------------------------------

print("\n" + "=" * 50)

print("BOOK PRICE AND RATING ANALYSIS REPORT")

print("=" * 50)

print("\n1. DATASET OVERVIEW")

print("Total Books:", len(cleaned_df))

print("Total Columns:", len(cleaned_df.columns))

print("\n2. PRICE ANALYSIS")

print(
    "Average Price: £",
    round(cleaned_df["Price"].mean(), 2)
)

print(
    "Highest Price: £",
    round(cleaned_df["Price"].max(), 2)
)

print(
    "Lowest Price: £",
    round(cleaned_df["Price"].min(), 2)
)

print("\n3. RATING ANALYSIS")

print(
    "Average Rating:",
    round(cleaned_df["Rating"].mean(), 2)
)

print("Highest Rating:", cleaned_df["Rating"].max())

print("Lowest Rating:", cleaned_df["Rating"].min())

print("\n4. RATING DISTRIBUTION")

print(
    cleaned_df["Rating"].value_counts().sort_index()
)

print("\n5. AVAILABILITY ANALYSIS")

print(cleaned_df["Availability"].value_counts())

print("\n" + "=" * 50)

print("REPORT COMPLETED")

print("=" * 50)

print("\nPROJECT EXECUTED SUCCESSFULLY!")
