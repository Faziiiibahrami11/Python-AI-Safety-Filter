# Python AI Safety Filter

## Overview

Python AI Safety Filter is a simple Python project designed to detect selected unsafe user requests using predefined phrases.

It demonstrates a basic approach to input filtering and responsible AI interaction.

## Features

- Detects predefined abusive and offensive requests
- Identifies selected unauthorized activity requests
- Uses phrase-based input filtering
- Provides predefined rejection messages
- Supports safe and normal user inputs

## Technologies

- Python
- String Processing
- Conditional Statements
- Basic Software Testing

## Project Structure

```text
Python-AI-Safety-Filter/
├── safety_filter.py
├── test_safety_filter.py
├── README.md
└── .gitignore
```

## How to Run

Make sure Python is installed.

Run the following command:

```bash
python safety_filter.py
```

## How It Works

The program checks user input against a predefined list of unsafe phrases.

If a matching phrase is detected, the request is rejected. Otherwise, the input is accepted by this basic filter.

## Testing

Run the test file using:

```bash
python test_safety_filter.py
```

## Limitations

This project uses predefined phrase matching. It is not a comprehensive AI moderation system and may not detect every unsafe request.

## Project Status

Basic implementation and test cases.
## Test Results

All three test cases were executed successfully:

- Abusive request detection: Passed
- Unauthorized access detection: Passed
- Safe educational request: Passed
## Author

Faezeh Bahrami rad
