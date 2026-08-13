# CGPA CALCULATOR

A command-line Python application that calculates your cumulative GPA on Carleton University's 12-point scale, reading grades directly from an Excel spreadsheet

## About

A learning project built to practice professional Python development practices: proper package structure, dependency management, automated testing, and clean version control.

## Features

- Calculates a **credit-weighted** CGPA on Carleton's 12-point scale
- Reads grades directly from an Excel spreadsheet
- Correctly handles non-GPA grades (e.g. SAT/NR)
- Cleans inconsistent data (extra whitespace, mixed formats)
- Covered by automated tests (pytest)

## Setup

1. Clone the repository:

```
git clone <your-repo-url>
cd cgpa_cal
```

2. Create and activate a virtual environment:

```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
```

3. Install the project and its dependencies:

```
   pip install -e .
```

## Usage

Run the calculator:

```
python -m cgpa.main
```

## Running Tests

```
pytest
```
