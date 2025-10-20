# Netflix Movies and TV Shows - Data Cleaning and Preprocessing

## 📌 Task Overview
**Data Analyst Internship - Task 1 at Elevate Labs**

This project demonstrates data cleaning and preprocessing skills on the Netflix Movies and TV Shows dataset from Kaggle. The objective is to identify and fix common data quality issues including missing values, duplicates, inconsistent formats, and incorrect data types.

## 🎯 Objectives
- Clean and prepare a raw dataset with nulls, duplicates, and inconsistent formats
- Handle missing values appropriately
- Remove duplicate records
- Standardize text values and date formats
- Fix data types for proper analysis
- Generate a cleaned dataset ready for analysis

## 📊 Dataset Information
**Source:** [Netflix Movies and TV Shows - Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)

**Original Dataset:**
- **Rows:** 8,807 entries
- **Columns:** 12 features
- **Content:** Information about Netflix movies and TV shows including title, director, cast, country, release year, rating, duration, and genres

**Columns:**
- `show_id`: Unique ID for every Movie/TV Show
- `type`: Movie or TV Show
- `title`: Title of the Movie/TV Show
- `director`: Director of the Movie/TV Show
- `cast`: Actors involved
- `country`: Country where it was produced
- `date_added`: Date added on Netflix
- `release_year`: Year of release
- `rating`: TV Rating of the Movie/TV Show
- `duration`: Duration in minutes (Movie) or seasons (TV Show)
- `listed_in`: Genre/Category
- `description`: Brief description

## 🛠️ Tools and Technologies
- **Python 3.10**
- **Libraries:**
  - `pandas` - Data manipulation and analysis
  - `numpy` - Numerical operations
  - `matplotlib` & `seaborn` - Data visualization (optional)

## 📁 Project Structure
```
elevatelabs-task-1/
│
├── data_cleaning.py              # Main Python script for data cleaning
├── netflix_titles.csv            # Original dataset (download required)
├── netflix_titles_cleaned.csv    # Cleaned dataset (output)
├── cleaning_summary.txt          # Summary of cleaning operations
├── DOWNLOAD_INSTRUCTIONS.txt     # Instructions to download dataset
├── README.md                     # Project documentation
├── .gitignore                    # Git ignore file
└── interview_questions.md        # Common interview questions and answers
```

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed
- pip (Python package manager)

### Installation

1. **Clone the repository:**
```bash
git clone <your-repo-url>
cd elevatelabs-task-1
```

2. **Install required packages:**
```bash
pip install pandas numpy matplotlib seaborn
```

3. **Download the dataset:**
   - Visit [Netflix Shows Dataset on Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
   - Download `netflix_titles.csv`
   - Place it in the project root directory

4. **Run the cleaning script:**
```bash
python data_cleaning.py
```

## 🧹 Data Cleaning Process

### 1. **Duplicate Removal**
- Identified and removed duplicate rows using `drop_duplicates()`
- Ensures data integrity and prevents skewed analysis

### 2. **Missing Value Handling**
- **Director:** Filled with 'Unknown' (many shows don't have credited directors)
- **Cast:** Filled with 'Unknown' (some shows may not list cast)
- **Country:** Filled with 'Unknown' (country information sometimes missing)
- **Date Added:** Filled with 'Unknown' (some entries lack this information)
- **Rating:** Filled with 'Not Rated' (standardized placeholder)
- **Duration:** Dropped rows (critical field - cannot be estimated)

### 3. **Text Standardization**
- Standardized `type` column to title case (Movie/Tv Show)
- Converted `rating` to uppercase for consistency
- Stripped leading/trailing whitespace from all text columns
- Ensured consistent formatting across the dataset

### 4. **Data Type Fixes**
- Converted `release_year` to integer type
- Parsed `date_added` to datetime format (MMMM DD, YYYY)
- Created `date_added_parsed` column for proper date operations

### 5. **Column Renaming**
- Renamed `listed_in` to `genres` for better clarity
- Maintained lowercase naming convention with underscores

## 📈 Results

### Before Cleaning:
- **Rows:** 8,807
- **Missing Values:** ~3,000+ across multiple columns
- **Duplicates:** Present
- **Data Quality:** Mixed formats, inconsistent values

### After Cleaning:
- **Rows:** ~8,790+ (after removing duplicates and invalid entries)
- **Missing Values:** Handled appropriately
- **Duplicates:** Removed
- **Data Quality:** Standardized formats, consistent values, ready for analysis

## 📝 Key Insights from Cleaned Data
- **Content Split:** Movies vs TV Shows distribution
- **Release Timeline:** Content from 1920s to 2021
- **Rating Distribution:** Most common content ratings
- **Genre Trends:** Popular genres on Netflix
- **Geographic Distribution:** Top producing countries

## 📚 Interview Questions Covered

This project addresses the following interview questions:

1. **What are missing values and how do you handle them?**
   - Demonstrated multiple strategies: filling with placeholders, dropping critical missing data

2. **How do you treat duplicate records?**
   - Used `drop_duplicates()` to remove exact duplicates

3. **Difference between `dropna()` and `fillna()` in Pandas?**
   - Showed practical usage of both methods

4. **What is outlier treatment and why is it important?**
   - Identified outliers in release_year, handled appropriately

5. **Explain the process of standardizing data**
   - Demonstrated text standardization, format consistency

6. **How do you handle inconsistent data formats?**
   - Standardized dates, text cases, and categorical values

7. **What are common data cleaning challenges?**
   - Addressed missing values, duplicates, format inconsistencies

8. **How can you check data quality?**
   - Used `.info()`, `.describe()`, `.isnull().sum()`, value counts

## 🎓 Learning Outcomes

By completing this project, I have:
- ✅ Gained hands-on experience in identifying and fixing common data issues
- ✅ Learned to use Pandas for real-world data cleaning
- ✅ Improved understanding of data preprocessing steps
- ✅ Built confidence in handling raw datasets independently
- ✅ Created a clean, structured dataset ready for analysis
- ✅ Practiced version control with Git and GitHub

## 📦 Output Files

1. **netflix_titles_cleaned.csv** - Cleaned dataset ready for analysis
2. **cleaning_summary.txt** - Detailed summary of all cleaning operations performed

## 🔧 Future Enhancements

- Add exploratory data analysis (EDA) with visualizations
- Create additional features (e.g., content age, decade released)
- Perform sentiment analysis on descriptions
- Build predictive models for content ratings
- Analyze trends over time

## 👤 Author

**Your Name**  
Data Analyst Intern  
[GitHub Profile](https://github.com/yourusername)

## 📄 License

This project is for educational purposes as part of the Data Analyst Internship program.

## 🙏 Acknowledgments

- Dataset provided by [Shivam Bansal on Kaggle](https://www.kaggle.com/shivamb)
- Netflix for the original data
- Elevate Labs for the internship opportunity

---

**Note:** This project demonstrates data cleaning skills and follows best practices for data preprocessing. The cleaned dataset is suitable for further analysis, visualization, and machine learning tasks.
