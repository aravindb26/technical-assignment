# Technical Assessment

This repository contains my three technical assignments covering Python, databases, artificial intelligence and project experience.

## Assignment 1: Python and databases

1. [Book API and SQLite](books.py)
2. [Student score API](api.py) and [score visualisation](scores.py)
3. [CSV import into SQLite](csv_import.py) with [sample data](users.csv)

The Python project I would like to share is [PII Defense](https://github.com/aravindb26/pii-defense). It detects and masks sensitive personal information using regular expressions, CSV and JSON.

I currently do not have a complex database project published on GitHub. I have a basic understanding of SQL and SQLite.

## Assignment 2: AI and LLMs

See [Assignment 2](assignment2.md) for my self assessment, chatbot architecture and choice of vector database.

## Assignment 3: Project

See [Assignment 3](assignment3.md) for my RideWise project.

## Running the examples

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run `python books.py` to fetch books and store them in SQLite.

Run `python api.py` in one terminal and `python scores.py` in another to calculate the average score and display a bar chart.

Run `python csv_import.py` to import the sample CSV file into SQLite.

The student API uses sample data. The SQLite examples may insert duplicate records if run more than once.
