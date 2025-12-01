# Bincom Python Basic Developer Test

This repository contains the solution for the Bincom Python Basic Developer Test.

## Files

- `bincom_test.py`: The main Python script that performs the analysis and implements the algorithms.
- `python_class_question.html`: The source data file containing the table of colors.
- `requirements.txt`: List of Python dependencies.
- `Dockerfile`: Configuration for running the application in Docker.

## Requirements

- Python 3.x
- PostgreSQL
- Docker (optional)

## Setup and Execution

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Configuration (Important):**
    
    This project uses a `.env` file to manage sensitive configuration like database passwords.
    
    - Copy the example configuration file:
      ```bash
      cp .env.example .env
      ```
      *(On Windows PowerShell: `Copy-Item .env.example .env`)*
      
    - Open `.env` and update the `DB_PASS` with your actual PostgreSQL password.

3.  **Run the Script:**
    ```bash
    python bincom_test.py
    ```

## Docker Support

You can also run the application using Docker.

1.  **Build the Image:**
    ```bash
    docker build -t bincom-test .
    ```

2.  **Run the Container:**
    ```bash
    docker run --env-file .env bincom-test
    ```
    *(Make sure you have your `.env` file configured locally first)*

## Database Setup

The script attempts to save color frequencies to a database.

1.  **PostgreSQL (Preferred):**
    - The script connects using credentials from the `.env` file.
    - If successful, it creates the `color_frequencies` table and inserts the data.

2.  **SQLite (Fallback):**
    - If PostgreSQL is not available (connection fails), the script automatically falls back to using a local SQLite database file named `bincom_test.db`.

## Features Implemented

1.  **Mean Color**: Calculated as the color with the frequency closest to the mean frequency.
2.  **Most Worn Color**: The mode of the color distribution.
3.  **Median Color**: The middle element of the sorted color list.
4.  **Variance**: Variance of the color frequencies.
5.  **Probability of Red**: Probability of picking Red at random.
6.  **Database Save**: Robust saving to Postgres with SQLite fallback.
7.  **Recursive Search**: Binary search algorithm.
8.  **Binary to Decimal**: Random 4-digit binary generator and converter.
9.  **Fibonacci Sum**: Sum of the first 50 Fibonacci numbers.

## My Output

```text
Total Colors: 95
Unique Colors: 11
Frequencies: Counter({'BLUE': 31, 'WHITE': 16, 'GREEN': 10, 'ORANGE': 9, 'RED': 9, 'BROWN': 6, 'YELLOW': 5, 'PINK': 5, 'CREAM': 2, 'ASH': 1, 'BLACK': 1})

1. Mean Color (Freq closest to mean 8.64): ORANGE, RED (Diff: 0.36)
2. Most Worn Color: BLUE (Freq: 31)
3. Median Color: GREEN
4. Variance of Frequencies: 75.05
5. Probability of Red: 0.0947

6. Saving to Database...
   Connected to PostgreSQL.
   Successfully saved to PostgreSQL database.

7. Recursive Search:
   List: [1, 14, 22, 32, 35, 60, 62, 63, 93, 93]
   Searching for: 63
   Found at index: 7

8. Generated Binary: 0110, Decimal: 6
9. Sum of first 50 Fibonacci numbers: 20365011073
```
