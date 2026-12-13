
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# --------------------------------------------------
# 1. SET PROJECT DIRECTORY
# --------------------------------------------------

if "__file__" in globals():
    BASE_DIR = Path(__file__).resolve().parent
else:
    BASE_DIR = Path.cwd()

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

file_path = BASE_DIR / "books_data.csv"

if not file_path.exists():
    raise FileNotFoundError(
        "books_data.csv not found. Place the CSV file "
        "in the same folder as this Python file or notebook."
    )

df = pd.read_csv(file_path)

print("\n========== ORIGINAL DATASET ==========")
print(df.head())

print("\n========== DATASET INFORMATION ==========")
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nMissing Values:")
print(df.isnull().sum())

# --------------------------------------------------
# 3. DATA CLEANING
# --------------------------------------------------

cleaned_df = df.copy()

# Clean Price column
cleaned_df["Price"] = (
    cleaned_df["Price"]
    .astype(str)
    .str.replace("£", "", regex=False)
    .str.replace(",", "", regex=False)
)

cleaned_df["Price"] = pd.to_numeric(
    cleaned_df["Price"], errors="coerce"
)

# Convert written ratings into numbers
rating_mapping = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

cleaned_df["Rating"] = (
    cleaned_df["Rating"]
    .replace(rating_mapping)
)

cleaned_df["Rating"] = pd.to_numeric(
    cleaned_df["Rating"], errors="coerce"
)

print("\n========== CLEANED DATASET ==========")
print(cleaned_df.head())

print("\n========== CLEANED DATA SUMMARY ==========")
print(cleaned_df[["Price", "Rating"]].describe())

# --------------------------------------------------
# 4. BASIC DATA ANALYSIS
# --------------------------------------------------

total_books = len(cleaned_df)

average_price = cleaned_df["Price"].mean()
highest_price = cleaned_df["Price"].max()
lowest_price = cleaned_df["Price"].min()
average_rating = cleaned_df["Rating"].mean()

print("\n========== BASIC ANALYSIS ==========")
print("Total Number of Books:", total_books)
print("Average Price: £", round(average_price, 2))
print("Highest Price: £", round(highest_price, 2))
print("Lowest Price: £", round(lowest_price, 2))
print("Average Rating:", round(average_rating, 2))

# Availability analysis
print("\n========== AVAILABILITY COUNT ==========")
print(cleaned_df["Availability"].value_counts())

# Top 10 expensive books
top_10_expensive = cleaned_df.nlargest(10, "Price")

print("\n========== TOP 10 EXPENSIVE BOOKS ==========")
print(top_10_expensive[["Book Title", "Price"]])

# --------------------------------------------------
# 5. DATA VISUALIZATION
# --------------------------------------------------

sns.set_style("whitegrid")

# Chart 1: Price Distribution
plt.figure(figsize=(10, 5))
sns.histplot(
    cleaned_df["Price"].dropna(),
    bins=20,
    kde=True
)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.show()

# Chart 2: Rating Count
plt.figure(figsize=(8, 5))
sns.countplot(
    data=cleaned_df,
    x="Rating",
    order=[1, 2, 3, 4, 5]
)
plt.title("Book Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.show()

# Chart 3: Top 10 Expensive Books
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

# Chart 4: Availability Distribution
plt.figure(figsize=(8, 6))
cleaned_df["Availability"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Book Availability Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()

# Chart 5: Average Price by Rating
average_price_by_rating = (
    cleaned_df.groupby("Rating")["Price"].mean().reset_index()
)

plt.figure(figsize=(8, 5))
sns.barplot(
    data=average_price_by_rating,
    x="Rating",
    y="Price"
)
plt.title("Average Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.show()

# --------------------------------------------------
# 6. SAVE CLEANED DATASET
# --------------------------------------------------

cleaned_file = BASE_DIR / "cleaned_books_data.csv"

cleaned_df.to_csv(cleaned_file, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", cleaned_file)

# --------------------------------------------------
# 7. CREATE AND SAVE ANALYSIS SUMMARY
# --------------------------------------------------

summary_df = pd.DataFrame({
    "Metric": [
        "Total Books",
        "Average Price",
        "Highest Price",
        "Lowest Price",
        "Average Rating"
    ],
    "Value": [
        total_books,
        round(average_price, 2),
        round(highest_price, 2),
        round(lowest_price, 2),
        round(average_rating, 2)
    ]
})

print("\n========== FINAL ANALYSIS REPORT ==========")
print(summary_df)

summary_file = BASE_DIR / "book_analysis_summary.csv"

summary_df.to_csv(summary_file, index=False)

print("\nAnalysis summary saved successfully!")
print("File:", summary_file)

print("\n========== PROJECT COMPLETED SUCCESSFULLY ==========")
