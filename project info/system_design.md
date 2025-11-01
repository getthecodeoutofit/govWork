
# System Design

This document outlines the system design for the rainfall and crop yield question-answering systems.

## Data Processing and Analysis

Before the data is loaded into the SQLite databases, it is first cleaned, analyzed, and visualized using a set of Python scripts. This step ensures that the data is consistent and free from errors.

*   **`rainfall_analysis.py`:** This script reads the raw rainfall data from `csv database/rainfall_tidy.csv`, cleans it, performs analysis (e.g., calculates average rainfall per subdivision), and generates visualizations. The cleaned data is saved to `csv database/rainfall_cleaned.csv`.

*   **`yield_analysis.py`:** This script reads the raw crop yield data from `csv database/Yield_of_Important_Crops_2019-20_Part_B.csv`, cleans the column names and data, performs analysis (e.g., calculates average yield per crop), and generates visualizations. The cleaned data is saved to `csv database/yield_cleaned.csv`.

## High-Level Overview

The system is designed to be a simple, command-line based question-answering system. It uses natural language processing to understand user questions, queries a SQLite database, and returns a human-readable answer.

The system is divided into two main parts:

1.  **Rainfall QA System:** Answers questions about rainfall data.
2.  **Crop Yield QA System:** Answers questions about crop yield data.

## Components

Each QA system consists of the following components:

1.  **Data Processing Scripts:** Python scripts for cleaning, analyzing, and visualizing the data.
    *   `rainfall_analysis.py`: For the rainfall data.
    *   `yield_analysis.py`: For the crop yield data.

2.  **Database:** A SQLite database that stores the data.
    *   `r.db`: For rainfall data.
    *   `yield.db`: For crop yield data.

3.  **Data Loading Script:** A Python script to create the database and load data from a CSV file.
    *   `db.py`: For the rainfall database.
    *   `yield_db.py`: For the crop yield database.

4.  **Question Parsing Module:** A Python module that uses regular expressions to parse natural language questions and extract key entities.
    *   `qs.py`: For the rainfall QA system.
    *   `yield_qs.py`: For the crop yield QA system.

5.  **Question-Answering Script:** The main script that takes a user's question, uses the question parsing module to understand the intent, queries the database, and provides an answer.
    *   `qry.py`: For the rainfall QA system.
    *   `yield_qa.py`: For the crop yield QA system.

## Data Flow

1.  The raw CSV data is first processed by the analysis scripts (`rainfall_analysis.py` and `yield_analysis.py`) to clean the data and generate visualizations.
2.  The cleaned data is then loaded into the SQLite databases by the data loading scripts (`db.py` and `yield_db.py`).
3.  The user runs the question-answering script with a question as a command-line argument.
4.  The script calls the appropriate question parsing module to parse the question and determine the user's intent.
5.  Based on the intent, the script constructs a SQL query.
6.  The script executes the query against the SQLite database.
7.  The script formats the query result into a human-readable answer and prints it to the console.


## Future Improvements

*   **Use a more robust NLP library:** Instead of regular expressions, a library like spaCy or NLTK could be used for more accurate intent and entity recognition.
*   **Use an ORM:** An Object-Relational Mapper (ORM) like SQLAlchemy could be used to interact with the database in a more Pythonic way and prevent SQL injection vulnerabilities.
*   **Web Interface:** A web interface could be created to make the system more user-friendly.
*   **API:** An API could be created to allow other applications to interact with the QA systems.
