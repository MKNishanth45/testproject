# Expense Tracker

A simple Python-based Expense Tracker.

## Features
- Add Expense
- List Expenses
- Calculate Total
- Save expenses using JSON

## Requirements
- Python 3.12+
- Docker Desktop (optional)

## Run Locally

python app.py

## Run Using Docker

docker build -t expense-tracker .

docker run -it --rm -v expense_data:/app/data expense-tracker