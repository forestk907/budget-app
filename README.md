# Budget App

A monthly budget planner with two interfaces:
- **Web app** (`app.py`) — runs in your browser via Flask
- **Command-line** (`budget.py`) — runs in the terminal

## Web App (Flask)

### Setup

Install Flask if you haven't already:

```
pip install flask
```

### Run

```
python app.py
```

Then open your browser to **http://127.0.0.1:5000**

### Features

- Enter your monthly income
- Add or remove expense rows dynamically
- View a formatted summary with:
  - Itemized expenses (sorted alphabetically)
  - Total expenses
  - Remaining balance highlighted in green, yellow, or red
  - Percentage of income unallocated

## Command-Line App

```
python budget.py
```

Prompts you to enter income and expenses one at a time, then prints a summary table.

## Requirements

- Python 3.x
- Flask (`pip install flask`) — only needed for the web app

## Project Structure

```
budget-app/
  app.py          # Flask web application
  budget.py       # Original command-line version
  templates/
    index.html    # Income + expense entry form
    summary.html  # Budget results page
  static/
    style.css     # Stylesheet
```
