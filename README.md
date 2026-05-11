# Clean the Netflix Dataset

This repository contains tools for cleaning the `netflix_titles.csv` dataset, including both a Jupyter Notebook and a standalone Python script.

## Dataset Information
- **Original Dataset:** `netflix_titles.csv`
- **Initial Shape:** 8,807 rows × 12 columns

## Cleaning Process

The data cleaning pipeline consists of the following steps:
1. **Remove Duplicates:** Ensures no duplicate rows exist in the dataset.
2. **Handle High-Null Text Columns:** Replaced missing values in the `director` (30% missing), `cast` (9.4% missing), and `country` (9.4% missing) columns with the string `"Unknown"` to preserve valuable rows.
3. **Drop Rows with Critical Nulls:** Removed a small number of rows missing critical information: `date_added` (10 rows), `rating` (4 rows), and `duration` (3 rows).

## Files

- `netflix_cleaning.ipynb`: A step-by-step Jupyter Notebook detailing the data cleaning process, complete with data audits and verifications. It also exports the final data to `netflix_titles_cleaned.csv`.
- `clean_data.py`: A streamlined Python script that performs the same cleaning operations.
- `netflix_titles.csv`: The raw input dataset.
- `main.py`: PyCharm project entry point boilerplate.

## Usage

**Using the Jupyter Notebook:**
Simply run all cells in `netflix_cleaning.ipynb` to explore the cleaning process, verify the changes, and generate the cleaned `.csv` output file.

**Using the Python Script:**
Run `python clean_data.py` from your terminal to output the final shape and a null count check of the cleaned dataset to the console.

Project link: https://roadmap.sh/projects/cleaning-netflix-dataset
