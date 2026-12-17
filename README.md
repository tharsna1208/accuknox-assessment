# AccuKnox Technical Assessment

This repository contains my Python solutions for the AccuKnox technical assessment.

## Assignment 1

### Task 1: Fetch Book Data from an API and Store in SQLite
- Fetches book information from the Open Library REST API.
- Extracts book title, author and publication year.
- Stores the retrieved records in a local SQLite database.
- Retrieves and displays the stored records.

**File:** `books_api.py`

### Task 2: Student Scores Analysis and Visualization
- Fetches student score data from a REST API.
- Calculates average scores for different subjects.
- Displays the results using a Matplotlib bar chart.

**File:** `student_scores.py`

### Task 3: Import CSV Data into SQLite
- Reads user information from a CSV file.
- Inserts names and email addresses into a SQLite database.
- Retrieves and displays the stored records.

**Files:** `csv_import.py`, `data/users.csv`

## Technologies Used
- Python
- REST APIs
- Requests
- SQLite
- CSV
- Matplotlib

## Installation

Install the required Python libraries:

```bash
pip install requests matplotlib
```

## How to Run

Run the following commands from the repository root directory:

```bash
python books_api.py
python student_scores.py
python csv_import.py
```

The SQLite database files are created locally when the scripts run.

## Repository Structure

```text
accuknox-assessment/
├── data/
│   └── users.csv
├── books_api.py
├── student_scores.py
├── csv_import.py
├── student_scores_chart.png
└── README.md
```
