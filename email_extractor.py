"""
Filename: email_extractor.py
Description: An automation script to extract unique email addresses from a text file.
Author: [Your Name]
Date: 2026-05-12
"""

import re
import os

def read_file(filepath):
    """
    Reads the content of the specified file.
    Args:
        filepath (str): Path to the input file.
    Returns:
        str: The content of the file, or None if the file is not found.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: The file '{filepath}' was not found.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred while reading: {e}")
        return None

def extract_emails(text):
    """
    Uses regular expressions to find all email addresses in a string.
    Args:
        text (str): The text to search.
    Returns:
        list: A list of all matched email addresses.
    """
    # Regex pattern as specified in the requirements
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(email_pattern, text)

def remove_duplicates(emails):
    """
    Removes duplicate emails from a list and sorts them alphabetically.
    Args:
        emails (list): List of email addresses.
    Returns:
        list: A sorted list of unique email addresses.
    """
    return sorted(list(set(emails)))

def save_emails(emails, output_path):
    """
    Writes a list of emails to an output file, one per line.
    Args:
        emails (list): List of unique emails.
        output_path (str): Path where the file will be saved.
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            for email in emails:
                file.write(email + '\n')
    except Exception as e:
        print(f"Error saving to file: {e}")

def print_summary(input_file, total, unique, output_file):
    """
    Prints a formatted summary of the automation task to the console.
    """
    print("  " + "─" * 37)
    print("  📧 Email Extractor — Python Automation")
    print("  " + "─" * 37)
    print(f"  Input file   : {input_file}")
    print(f"  Total found  : {total}")
    print(f"  Unique emails: {unique}")
    print(f"  Saved to     : {output_file}")
    print("  " + "─" * 37)
    print("  ✅ Done! Open extracted_emails.txt to view results.")

def main():
    """
    Orchestrates the email extraction process.
    """
    # Configuration
    default_input = "sample_input.txt"
    output_filename = "extracted_emails.txt"
    
    # Get user input for filename
    user_input = input(f"Enter the input filename (default: {default_input}): ").strip()
    input_filename = user_input if user_input else default_input
    
    # 1. Read file
    content = read_file(input_filename)
    if content is None:
        return

    # 2. Extract emails
    all_emails = extract_emails(content)
    total_found = len(all_emails)
    
    # 3. Remove duplicates
    unique_emails = remove_duplicates(all_emails)
    unique_count = len(unique_emails)
    
    # 4. Save results
    save_emails(unique_emails, output_filename)
    
    # 5. Print summary
    print_summary(input_filename, total_found, unique_count, output_filename)

if __name__ == "__main__":
    main()
