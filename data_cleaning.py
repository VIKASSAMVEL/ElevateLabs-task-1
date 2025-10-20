"""
Netflix Movies and TV Shows - Data Cleaning and Preprocessing
Task 1: Data Analyst Internship
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# Load the dataset
print("Loading Netflix dataset...")
df = pd.read_csv('dataset/netflix_titles.csv')

# Display basic information
print("\n" + "="*80)
print("INITIAL DATASET INFORMATION")
print("="*80)
print(f"\nDataset Shape: {df.shape}")
print(f"Total Rows: {df.shape[0]}")
print(f"Total Columns: {df.shape[1]}")

print("\n" + "-"*80)
print("Column Names and Data Types:")
print("-"*80)
print(df.dtypes)

print("\n" + "-"*80)
print("First 5 Rows:")
print("-"*80)
print(df.head())

# Check for missing values
print("\n" + "="*80)
print("MISSING VALUES ANALYSIS")
print("="*80)
missing_values = df.isnull().sum()
missing_percentage = (df.isnull().sum() / len(df)) * 100
missing_df = pd.DataFrame({
    'Column': missing_values.index,
    'Missing_Count': missing_values.values,
    'Missing_Percentage': missing_percentage.values
})
print(missing_df[missing_df['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False))

# Check for duplicate rows
print("\n" + "="*80)
print("DUPLICATE ROWS ANALYSIS")
print("="*80)
duplicate_count = df.duplicated().sum()
print(f"Number of duplicate rows: {duplicate_count}")

# Store original dataset info for summary
original_shape = df.shape
original_missing = df.isnull().sum().sum()
original_duplicates = duplicate_count

# DATA CLEANING PROCESS
print("\n" + "="*80)
print("STARTING DATA CLEANING PROCESS")
print("="*80)

# 1. Remove duplicate rows
print("\n1. Removing duplicate rows...")
df_cleaned = df.drop_duplicates()
print(f"   Removed {original_shape[0] - df_cleaned.shape[0]} duplicate rows")

# 2. Handle missing values
print("\n2. Handling missing values...")

# For 'director' - fill with 'Unknown'
if 'director' in df_cleaned.columns:
    director_missing = df_cleaned['director'].isnull().sum()
    df_cleaned['director'] = df_cleaned['director'].fillna('Unknown')
    print(f"   - 'director': Filled {director_missing} missing values with 'Unknown'")

# For 'cast' - fill with 'Unknown'
if 'cast' in df_cleaned.columns:
    cast_missing = df_cleaned['cast'].isnull().sum()
    df_cleaned['cast'] = df_cleaned['cast'].fillna('Unknown')
    print(f"   - 'cast': Filled {cast_missing} missing values with 'Unknown'")

# For 'country' - fill with 'Unknown'
if 'country' in df_cleaned.columns:
    country_missing = df_cleaned['country'].isnull().sum()
    df_cleaned['country'] = df_cleaned['country'].fillna('Unknown')
    print(f"   - 'country': Filled {country_missing} missing values with 'Unknown'")

# For 'date_added' - fill with 'Unknown' or drop (we'll fill with Unknown)
if 'date_added' in df_cleaned.columns:
    date_missing = df_cleaned['date_added'].isnull().sum()
    df_cleaned['date_added'] = df_cleaned['date_added'].fillna('Unknown')
    print(f"   - 'date_added': Filled {date_missing} missing values with 'Unknown'")

# For 'rating' - fill with 'Not Rated'
if 'rating' in df_cleaned.columns:
    rating_missing = df_cleaned['rating'].isnull().sum()
    df_cleaned['rating'] = df_cleaned['rating'].fillna('Not Rated')
    print(f"   - 'rating': Filled {rating_missing} missing values with 'Not Rated'")

# For 'duration' - drop rows as duration is critical
if 'duration' in df_cleaned.columns:
    duration_missing = df_cleaned['duration'].isnull().sum()
    if duration_missing > 0:
        df_cleaned = df_cleaned.dropna(subset=['duration'])
        print(f"   - 'duration': Dropped {duration_missing} rows with missing duration")

# 3. Standardize text values
print("\n3. Standardizing text values...")

# Standardize 'type' column (Movie/TV Show)
if 'type' in df_cleaned.columns:
    df_cleaned['type'] = df_cleaned['type'].str.strip().str.title()
    print(f"   - 'type': Standardized to title case")
    print(f"     Unique values: {df_cleaned['type'].unique()}")

# Standardize 'rating' column
if 'rating' in df_cleaned.columns:
    df_cleaned['rating'] = df_cleaned['rating'].str.strip().str.upper()
    print(f"   - 'rating': Standardized to uppercase")

# Strip whitespace from text columns
text_columns = ['title', 'director', 'cast', 'country', 'listed_in', 'description']
for col in text_columns:
    if col in df_cleaned.columns:
        df_cleaned[col] = df_cleaned[col].astype(str).str.strip()
print(f"   - Stripped whitespace from text columns")

# 4. Fix data types
print("\n4. Fixing data types...")

# Convert release_year to integer
if 'release_year' in df_cleaned.columns:
    df_cleaned['release_year'] = df_cleaned['release_year'].astype(int)
    print(f"   - 'release_year': Converted to integer")

# Convert date_added to datetime (for valid dates)
if 'date_added' in df_cleaned.columns:
    def parse_date(date_str):
        if date_str == 'Unknown':
            return pd.NaT
        try:
            return pd.to_datetime(date_str.strip(), format='%B %d, %Y')
        except Exception:
            return pd.NaT
    
    df_cleaned['date_added_parsed'] = df_cleaned['date_added'].apply(parse_date)  # type: ignore
    valid_dates = df_cleaned['date_added_parsed'].notna().sum()
    print(f"   - 'date_added': Parsed {valid_dates} valid dates to datetime format")

# 5. Rename columns for consistency
print("\n5. Renaming columns for consistency...")
column_mapping = {
    'show_id': 'show_id',
    'type': 'type',
    'title': 'title',
    'director': 'director',
    'cast': 'cast',
    'country': 'country',
    'date_added': 'date_added',
    'release_year': 'release_year',
    'rating': 'rating',
    'duration': 'duration',
    'listed_in': 'genres',
    'description': 'description'
}
df_cleaned = df_cleaned.rename(columns=column_mapping)
print(f"   - Renamed 'listed_in' to 'genres'")

# Final dataset information
print("\n" + "="*80)
print("CLEANED DATASET INFORMATION")
print("="*80)
print(f"\nDataset Shape: {df_cleaned.shape}")
print(f"Total Rows: {df_cleaned.shape[0]}")
print(f"Total Columns: {df_cleaned.shape[1]}")

print("\n" + "-"*80)
print("Missing Values After Cleaning:")
print("-"*80)
missing_after = df_cleaned.isnull().sum()
missing_percentage_after = (df_cleaned.isnull().sum() / len(df_cleaned)) * 100
missing_df_after = pd.DataFrame({
    'Column': missing_after.index,
    'Missing_Count': missing_after.values,
    'Missing_Percentage': missing_percentage_after.values
})
print(missing_df_after[missing_df_after['Missing_Count'] > 0].sort_values('Missing_Count', ascending=False))

print("\n" + "-"*80)
print("Data Types After Cleaning:")
print("-"*80)
print(df_cleaned.dtypes)

# Save cleaned dataset
print("\n" + "="*80)
print("SAVING CLEANED DATASET")
print("="*80)
df_cleaned.to_csv('netflix_titles_cleaned.csv', index=False)
print("Cleaned dataset saved as 'netflix_titles_cleaned.csv'")

# Generate summary report
print("\n" + "="*80)
print("GENERATING SUMMARY REPORT")
print("="*80)

summary = f"""
DATA CLEANING SUMMARY REPORT
Netflix Movies and TV Shows Dataset
================================================================================

ORIGINAL DATASET:
- Total Rows: {original_shape[0]:,}
- Total Columns: {original_shape[1]}
- Total Missing Values: {original_missing:,}
- Duplicate Rows: {original_duplicates}

CLEANING ACTIONS PERFORMED:

1. DUPLICATE REMOVAL
   - Removed {original_shape[0] - df_cleaned.shape[0]} duplicate rows
   
2. MISSING VALUE HANDLING
   - 'director': Filled missing values with 'Unknown'
   - 'cast': Filled missing values with 'Unknown'
   - 'country': Filled missing values with 'Unknown'
   - 'date_added': Filled missing values with 'Unknown'
   - 'rating': Filled missing values with 'Not Rated'
   - 'duration': Dropped rows with missing duration (critical field)
   
3. TEXT STANDARDIZATION
   - Standardized 'type' column to title case (Movie/Tv Show)
   - Standardized 'rating' column to uppercase
   - Stripped whitespace from all text columns
   
4. DATA TYPE FIXES
   - Converted 'release_year' to integer
   - Parsed 'date_added' to datetime format
   
5. COLUMN RENAMING
   - Renamed 'listed_in' to 'genres' for better clarity

CLEANED DATASET:
- Total Rows: {df_cleaned.shape[0]:,}
- Total Columns: {df_cleaned.shape[1]}
- Rows Removed: {original_shape[0] - df_cleaned.shape[0]}
- Data Quality: Improved significantly with standardized formats

KEY INSIGHTS:
- Content Types: {df_cleaned['type'].value_counts().to_dict()}
- Date Range: {df_cleaned['release_year'].min()} - {df_cleaned['release_year'].max()}
- Most Common Rating: {df_cleaned['rating'].mode()[0] if len(df_cleaned['rating'].mode()) > 0 else 'N/A'}

OUTPUT FILES:
- netflix_titles_cleaned.csv: Cleaned dataset ready for analysis
- cleaning_summary.txt: This summary report

================================================================================
Completed on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}
================================================================================
"""

print(summary)

# Save summary to file
with open('cleaning_summary.txt', 'w') as f:
    f.write(summary)
print("\nSummary report saved as 'cleaning_summary.txt'")

print("\n" + "="*80)
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("="*80)
