"""
Email Validator - Main Script
Simple script to validate emails in Excel files
"""

import os
import sys

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from excel_processor import ExcelProcessor

def main():
    """Main function"""
    
    print("="*60)
    print("Email Validator for Excel")
    print("="*60)
    
    # Get input file
    if len(sys.argv) < 2:
        print("\nUsage: python main.py <input_file.xlsx>")
        print("\nExample:")
        print("  python main.py input/emails.xlsx")
        print("  python main.py input/emails.xlsx --no-domain-check")
        sys.exit(1)
    
    input_file = sys.argv[1]
    
    # Check if file exists
    if not os.path.exists(input_file):
        print(f"\nError: File not found: {input_file}")
        sys.exit(1)
    
    # Check domain option
    check_domain = '--no-domain-check' not in sys.argv
    
    try:
        # Process the file
        processor = ExcelProcessor(check_domain=check_domain)
        output_file = processor.process(input_file)
        
        print("\n✓ Success! Check the output folder for results.")
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
