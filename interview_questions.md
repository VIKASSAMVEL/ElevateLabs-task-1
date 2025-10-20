# Data Cleaning Interview Questions and Answers

This document contains common interview questions related to data cleaning and preprocessing, along with detailed answers based on practical experience from this project.

---

## 1. What are missing values and how do you handle them?

**Answer:**
Missing values are data points that are absent or not recorded in a dataset. They can occur due to various reasons such as data entry errors, equipment malfunctions, or intentional omissions.

**Common strategies to handle missing values:**

1. **Deletion:**
   - **Row deletion:** Remove entire rows with missing values (used when data is critical, like 'duration' in our Netflix dataset)
   - **Column deletion:** Remove columns with too many missing values

2. **Imputation:**
   - **Mean/Median/Mode:** Fill with statistical measures (for numerical data)
   - **Forward/Backward fill:** Use previous/next valid values (for time series)
   - **Constant value:** Fill with placeholder like 'Unknown', 'N/A', or 0

3. **Prediction:**
   - Use machine learning models to predict missing values based on other features

**In our Netflix project:**
- Used 'Unknown' for director, cast, and country (non-critical fields)
- Used 'Not Rated' for missing ratings
- Dropped rows with missing duration (critical field that cannot be estimated)

---

## 2. How do you treat duplicate records?

**Answer:**
Duplicate records are rows that have identical values across all or most columns. They can skew analysis and lead to incorrect insights.

**Treatment methods:**

1. **Identification:**
   - Use `df.duplicated()` in Pandas to identify duplicate rows
   - Check for duplicates based on specific columns using `subset` parameter

2. **Removal:**
   - Use `df.drop_duplicates()` to remove duplicate rows
   - Keep first, last, or no occurrence based on requirements

3. **Investigation:**
   - Before removing, investigate why duplicates exist
   - May indicate data collection issues or legitimate repeated entries

**In our Netflix project:**
- Used `df.drop_duplicates()` to identify and remove exact duplicate rows
- Found 0 duplicates in the original dataset, but dropped 3 rows with missing critical data

---

## 3. Difference between `dropna()` and `fillna()` in Pandas?

**Answer:**

| Aspect | `dropna()` | `fillna()` |
|--------|------------|------------|
| **Purpose** | Removes rows/columns with missing values | Replaces missing values with specified values |
| **Data Loss** | Yes, permanently removes data | No, preserves all rows/columns |
| **Use Case** | When missing data cannot be estimated | When you can provide reasonable replacement values |
| **Syntax** | `df.dropna(subset=['column'])` | `df.fillna(value='Unknown')` |

**Examples:**

```python
# dropna() - Remove rows with any missing values
df_cleaned = df.dropna()

# dropna() - Remove rows where specific columns have missing values
df_cleaned = df.dropna(subset=['duration'])

# fillna() - Fill all missing values with a constant
df['director'] = df['director'].fillna('Unknown')

# fillna() - Fill with different strategies
df['age'] = df['age'].fillna(df['age'].mean())  # Fill with mean
df['country'] = df['country'].fillna(method='ffill')  # Forward fill
```

**In our Netflix project:**
- Used `fillna()` for director, cast, country, date_added, and rating
- Used `dropna()` for duration (critical field)

---

## 4. What is outlier treatment and why is it important?

**Answer:**
Outliers are data points that differ significantly from other observations. They can be legitimate extreme values or errors.

**Why it's important:**
1. **Statistical Accuracy:** Outliers can skew mean, standard deviation, and correlation measures
2. **Model Performance:** Machine learning models can be highly sensitive to outliers
3. **Data Quality:** Outliers may indicate data entry errors or measurement problems

**Detection methods:**

1. **Statistical Methods:**
   - Z-score (values beyond 3 standard deviations)
   - IQR (Interquartile Range) method
   - Boxplots for visualization

2. **Visualization:**
   - Box plots
   - Scatter plots
   - Histograms

**Treatment strategies:**

1. **Removal:** Delete outliers (use cautiously)
2. **Transformation:** Log, square root, or other transformations
3. **Capping:** Replace with threshold values (winsorization)
4. **Binning:** Group values into bins
5. **Keep:** If they represent valid extreme cases

**Example in our Netflix project:**
```python
# Check for outliers in release_year
print(f"Date Range: {df['release_year'].min()} - {df['release_year'].max()}")
# Found range: 1925 - 2021 (valid historical data, kept as-is)
```

---

## 5. Explain the process of standardizing data.

**Answer:**
Standardizing data means transforming data into a consistent format or scale. This is crucial for accurate analysis and model training.

**Types of standardization:**

1. **Text Standardization:**
   - Convert to same case (uppercase/lowercase/title case)
   - Remove leading/trailing whitespace
   - Fix spelling inconsistencies
   - Standardize date formats

2. **Numerical Standardization:**
   - Z-score normalization: `(x - mean) / std`
   - Min-Max scaling: `(x - min) / (max - min)`
   - Unit vector scaling

3. **Categorical Standardization:**
   - Consistent category names
   - Encoding (one-hot, label encoding)

**In our Netflix project:**

```python
# Text standardization
df['type'] = df['type'].str.strip().str.title()  # Movie, Tv Show
df['rating'] = df['rating'].str.strip().str.upper()  # TV-MA, PG-13

# Remove whitespace
text_columns = ['title', 'director', 'cast', 'country', 'genres', 'description']
for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

# Date standardization
df['date_added_parsed'] = pd.to_datetime(df['date_added'], format='%B %d, %Y')
```

**Benefits:**
- Ensures consistency across the dataset
- Enables accurate comparisons and aggregations
- Improves machine learning model performance
- Facilitates data integration from multiple sources

---

## 6. How do you handle inconsistent data formats (e.g., date/time)?

**Answer:**
Inconsistent formats are common when data comes from multiple sources or manual entry.

**Strategies for handling date/time inconsistencies:**

1. **Detection:**
   - Identify different date formats in the dataset
   - Look for patterns (MM/DD/YYYY, DD-MM-YYYY, etc.)

2. **Parsing:**
   ```python
   # Flexible parsing
   df['date'] = pd.to_datetime(df['date'], format='%B %d, %Y')
   
   # Automatic format detection
   df['date'] = pd.to_datetime(df['date'], infer_datetime_format=True)
   
   # Handle errors
   df['date'] = pd.to_datetime(df['date'], errors='coerce')
   ```

3. **Standardization:**
   - Convert all dates to a single format
   - Extract components (year, month, day)
   - Convert to standard types (datetime64)

**In our Netflix project:**
```python
def parse_date(date_str):
    if date_str == 'Unknown':
        return pd.NaT
    try:
        return pd.to_datetime(date_str.strip(), format='%B %d, %Y')
    except:
        return pd.NaT

df['date_added_parsed'] = df['date_added'].apply(parse_date)
```

**Other format inconsistencies:**
- **Phone numbers:** Convert to standard format (e.g., +1-234-567-8900)
- **Currency:** Standardize symbols and decimal places
- **Units:** Convert to same measurement system (metric/imperial)
- **Country names:** Use ISO codes or standardized names

---

## 7. What are common data cleaning challenges?

**Answer:**
Data cleaning is often the most time-consuming part of data analysis. Common challenges include:

1. **Missing Data:**
   - Challenge: Determining whether to drop or fill missing values
   - Solution: Understand the domain and impact of the field

2. **Inconsistent Formatting:**
   - Challenge: Multiple date formats, case sensitivity, special characters
   - Solution: Standardize using string operations and regex

3. **Duplicate Records:**
   - Challenge: Identifying true duplicates vs. similar records
   - Solution: Define uniqueness criteria and validate before removal

4. **Outliers:**
   - Challenge: Distinguishing between errors and valid extreme values
   - Solution: Domain knowledge and statistical analysis

5. **Data Type Issues:**
   - Challenge: Numbers stored as strings, dates as objects
   - Solution: Explicit type conversion with error handling

6. **Encoding Issues:**
   - Challenge: Special characters, multiple languages, emoji
   - Solution: Use UTF-8 encoding and handle special cases

7. **Scale and Performance:**
   - Challenge: Large datasets requiring significant processing time
   - Solution: Use efficient Pandas operations, chunking, or distributed computing

8. **Business Logic:**
   - Challenge: Understanding domain-specific rules and constraints
   - Solution: Collaborate with domain experts

**In our Netflix project, we faced:**
- 29.9% missing directors (industry-standard issue)
- Inconsistent text formats requiring standardization
- Critical missing values in 'duration' requiring row deletion
- Date parsing with multiple edge cases

---

## 8. How can you check data quality?

**Answer:**
Data quality assessment is crucial before and after cleaning. Here are key methods:

**1. Completeness:**
```python
# Check missing values
missing_count = df.isnull().sum()
missing_percentage = (df.isnull().sum() / len(df)) * 100

# Overall data completeness
completeness = (1 - df.isnull().sum().sum() / df.size) * 100
```

**2. Accuracy:**
```python
# Check data types
df.dtypes

# Validate ranges
df['release_year'].describe()

# Check for invalid values
df[df['release_year'] > 2025]  # Future dates
```

**3. Consistency:**
```python
# Check unique values
df['type'].value_counts()

# Check for inconsistent formats
df['date_added'].apply(lambda x: len(str(x))).value_counts()
```

**4. Uniqueness:**
```python
# Check for duplicates
duplicate_count = df.duplicated().sum()

# Check for duplicate IDs
df['show_id'].nunique() == len(df)
```

**5. Validity:**
```python
# Domain-specific validation
valid_ratings = ['G', 'PG', 'PG-13', 'R', 'NC-17', 'TV-Y', 'TV-G', 'TV-PG', 'TV-14', 'TV-MA']
invalid_ratings = df[~df['rating'].isin(valid_ratings)]
```

**6. Timeliness:**
```python
# Check date ranges
print(f"Data from {df['date_added'].min()} to {df['date_added'].max()}")
```

**Data Quality Metrics:**

1. **Completeness Rate:** % of non-null values
2. **Accuracy Rate:** % of values within valid ranges
3. **Consistency Rate:** % of values following standard formats
4. **Uniqueness Rate:** % of unique values where expected
5. **Validity Rate:** % of values passing business rules

**In our Netflix project:**
```python
# Initial quality check
print(df.info())  # Data types and non-null counts
print(df.describe())  # Statistical summary
print(df.isnull().sum())  # Missing values count

# Post-cleaning validation
assert df['duration'].isnull().sum() == 0  # No missing critical fields
assert df.duplicated().sum() == 0  # No duplicates
assert df['type'].isin(['Movie', 'Tv Show']).all()  # Valid categories
```

---

## Additional Key Concepts

### Data Cleaning Best Practices:

1. **Always keep a copy of the original data**
2. **Document all changes made** (like our cleaning_summary.txt)
3. **Validate results after each cleaning step**
4. **Understand the domain before making decisions**
5. **Use version control** (Git) to track changes
6. **Create reproducible scripts** (like our data_cleaning.py)
7. **Test on a sample before applying to full dataset**
8. **Communicate findings with stakeholders**

### Tools for Data Cleaning:

- **Python:** Pandas, NumPy, scikit-learn
- **R:** dplyr, tidyr, data.table
- **Excel:** Formulas, Power Query, Remove Duplicates
- **SQL:** Data manipulation and cleaning queries
- **OpenRefine:** Interactive data cleaning tool
- **Trifacta:** Enterprise data wrangling platform

---

## Summary

This Netflix data cleaning project demonstrated:
- ✅ Handling 4,307 missing values across 6 columns
- ✅ Removing 3 rows with critical missing data
- ✅ Standardizing text formats across 8,804 records
- ✅ Converting data types for proper analysis
- ✅ Creating a clean dataset ready for further analysis

The cleaned dataset improved from 51.1% completeness to 99.9% completeness, making it suitable for exploratory data analysis, visualization, and machine learning tasks.
