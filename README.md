# Student Academic Management System

An object-oriented Python application for maintaining student profiles, marks, and attendance. It stores records in a CSV file and generates readable text report cards.

## Run

From this folder:

```sh
python main.py
```

Requires Python 3.9 or later and uses only the standard library. Student data is stored in `data/students.csv`; report cards are written to `reports/`.

## Features

- Register, search, update, and delete student profiles
- Record subject marks and calculate averages and grades
- Track daily attendance and calculate attendance percentage
- Generate and save academic report cards
- Persist student, mark, and attendance information using CSV
- Validate inputs and handle missing records and file errors

## Test

```sh
python -m unittest discover -s tests -v
```

See `docs/` for the problem analysis, UML class diagram, flowcharts, pseudocode, and exception and testing reports.
