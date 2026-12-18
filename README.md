
# AccuKnox Technical Assessment

This repository contains my Python solutions for the AccuKnox technical assessment.

## Assignment 1: Python and Database Tasks

### Task 1: Fetch Book Data from API and Store in SQLite
- Fetches book information from the Open Library REST API.
- Extracts book title, author and publication year.
- Stores records in a local SQLite database.
- Retrieves and displays stored records.

File: `assignment_1/books_api.py`

### Task 2: Student Scores Analysis and Visualization
- Fetches student score data from a REST API.
- Calculates average scores for different subjects.
- Visualizes the results using a Matplotlib bar chart.

Files:
- `assignment_1/student_scores.py`
- `assignment_1/student_scores_chart.png`

### Task 3: Import CSV Data into SQLite
- Reads user information from a CSV file.
- Inserts names and email addresses into SQLite.
- Retrieves and displays stored records.

Files:
- `assignment_1/csv_import.py`
- `assignment_1/data/users.csv`

### Task 4: Most Complex Python Project

**BharatYatraLM**

An AI-powered tourism recommendation project using Python, Transformer models, and retrieval-based techniques.

- [GitHub Repository](https://github.com/tharsna1208/BharatYatraLM)
- [Training Implementation](https://github.com/tharsna1208/BharatYatraLM/blob/main/train_model_v4.py)

### Task 5: Database Implementation

SQLite implementations developed for this assessment:

- [Books API and SQLite](assignment_1/books_api.py)
- [CSV to SQLite](assignment_1/csv_import.py)

## Technologies Used
- Python
- REST APIs
- Requests
- SQLite
- CSV
- Matplotlib

## Installation

```bash
pip install -r requirements.txt
```

## How to Run

```bash
python assignment_1/books_api.py
python assignment_1/student_scores.py
python assignment_1/csv_import.py
```

## Repository Structure

```text
accuknox-assessment/
├── assignment_1/
│   ├── data/
│   │   └── users.csv
│   ├── books_api.py
│   ├── csv_import.py
│   ├── student_scores.py
│   └── student_scores_chart.png
├── README.md
└── requirements.txt
```
