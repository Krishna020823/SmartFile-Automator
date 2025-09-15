
# Python File Automation Project

This project automates and manages files in a directory with advanced features for organization, reporting, and safety. It is designed to showcase practical Python automation skills for your resume.

## Features

- **Organize Files by Type:** Automatically sort files into folders (Images, Documents, Videos, etc.)
- **Bulk Rename Files:** Rename files in a directory using a custom pattern
- **Generate Summary Report:** Create a report of file types and counts in a directory
- **Scheduling:** Run file organization at regular intervals using a scheduler
- **Email Notifications:** Receive an email when automation tasks complete
- **Duplicate File Detection & Removal:** Detect duplicate files by content and optionally remove them
- **Logging:** All actions and errors are logged to `automation.log` for auditing and debugging
- **File Content Search:** Search for files containing a specific keyword or phrase
- **Undo/Restore Last Operation:** Undo the last move or delete operation performed by the script

## Setup

1. Install Python 3.7 or higher
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Organize Files (with all advanced features)

Run:
```bash
python organize_files.py
```
You will be prompted for:
- Directory to organize
- Run once or schedule (and interval if scheduled)
- Email address for notification (optional)
- Whether to remove duplicate files
- Whether to search for a keyword in files
- Whether to undo the last operation

### Bulk Rename Files

Run:
```bash
python rename_files.py
```
Follow the prompts for directory and filename pattern.

### Generate Summary Report

Run:
```bash
python generate_report.py
```
Follow the prompt for directory.

## Logging
All actions and errors are saved to `automation.log` in the project directory.

## Undo/Restore
After running `organize_files.py`, you can undo the last move or delete operation when prompted, restoring files as needed.

## License
MIT License
