# Email Extractor - CodeAlpha Python Internship

## Project Overview
This Python automation script extracts unique email addresses from any text file. It is designed to handle large amounts of unstructured text, identifying valid email patterns and removing duplicates.

## Features
- **Regex Extraction**: Uses standard regular expressions to find email addresses.
- **De-duplication**: Automatically removes duplicate entries and sorts the results alphabetically.
- **Formatted Summary**: Provides clear console feedback on the number of emails found and saved.
- **Error Handling**: Gracefully handles missing files and read/write errors.

## How to Run
1. Ensure you have an input text file (a `sample_input.txt` is provided).
2. Run the script:

```bash
python email_extractor.py
```

3. Follow the prompt to enter the filename (or press Enter for the default).
4. View the results in `extracted_emails.txt`.

## Python Concepts Covered
- `re` module for pattern matching.
- File handling with context managers (`with open(...)`).
- Sets for efficient duplicate removal.
- Sorting lists.
- Input validation and exception handling.
