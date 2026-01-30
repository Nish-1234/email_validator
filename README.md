# Email Validator for Excel

Simple Python tool to validate emails in Excel files.

## Features
- Validates email syntax
- Checks if domain exists
- Adds VALID/INVALID column next to email column
- Auto-detects email column

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Place your Excel file in the input folder
```
input/your_file.xlsx
```

### 3. Run the validator
```bash
python main.py input/your_file.xlsx
```

### 4. Check the output folder
```
output/your_file_validated_TIMESTAMP.xlsx
```

## Usage Examples

Basic usage (with domain check):
```bash
python main.py input/emails.xlsx
```

Fast mode (syntax only, no domain check):
```bash
python main.py input/emails.xlsx --no-domain-check
```

## Input Format

Your Excel file should have a column with email addresses:

| Name       | Email              | Phone      |
|------------|--------------------|------------|
| John Doe   | john@example.com   | 1234567890 |
| Jane Smith | jane@invalid       | 9876543210 |

## Output Format

The output file will have a new "Email_Validation" column:

| Name       | Email              | Email_Validation | Phone      |
|------------|--------------------|------------------|------------|
| John Doe   | john@example.com   | VALID            | 1234567890 |
| Jane Smith | jane@invalid       | INVALID          | 9876543210 |

## Folder Structure

```
email_validator/
├── main.py              # Run this file
├── requirements.txt     # Dependencies
├── README.md           # This file
├── src/                # Source code
├── input/              # Put Excel files here
├── output/             # Validated files here
└── logs/               # Log files
```

## Troubleshooting

**"Module not found" error**
```bash
pip install -r requirements.txt
```

**"File not found" error**
Make sure file path is correct:
```bash
python main.py input/your_file.xlsx
```

**DNS timeout errors**
Use fast mode:
```bash
python main.py input/your_file.xlsx --no-domain-check
```

## Requirements
- Python 3.7+
- Internet connection (for domain checking)
