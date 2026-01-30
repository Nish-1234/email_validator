"""
Excel Processor Module
Reads Excel, validates emails, adds VALID/INVALID column
"""

import pandas as pd
import os
from datetime import datetime
from email_validator import EmailValidator

class ExcelProcessor:
    """Process Excel files with email validation"""
    
    def __init__(self, check_domain=True):
        self.validator = EmailValidator(check_domain=check_domain)
    
    def process(self, input_file, email_column=None):
        """
        Process Excel file and add validation column
        Returns: output file path
        """
        print(f"Reading file: {input_file}")
        
        # Read Excel
        df = pd.read_excel(input_file)
        print(f"Loaded {len(df)} rows")
        
        # Find email column
        if email_column is None:
            email_column = self._find_email_column(df)
        
        if email_column not in df.columns:
            raise ValueError(f"Column '{email_column}' not found")
        
        print(f"Validating emails in column: {email_column}")
        
        # Validate emails and add result column
        validation_results = []
        for idx, email in enumerate(df[email_column], 1):
            result = self.validator.validate(email)
            validation_results.append(result)
            
            if idx % 100 == 0:
                print(f"Processed {idx}/{len(df)} emails")
        
        # Add validation column right after email column
        email_col_index = df.columns.get_loc(email_column)
        df.insert(email_col_index + 1, 'Email_Validation', validation_results)
        
        # Generate output filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"output/{base_name}_validated_{timestamp}.xlsx"
        
        # Save output
        os.makedirs('output', exist_ok=True)
        df.to_excel(output_file, index=False, engine='openpyxl')
        
        # Print summary
        valid_count = validation_results.count('VALID')
        invalid_count = validation_results.count('INVALID')
        
        print(f"\n{'='*50}")
        print(f"Validation Complete!")
        print(f"{'='*50}")
        print(f"Total emails: {len(validation_results)}")
        print(f"Valid: {valid_count}")
        print(f"Invalid: {invalid_count}")
        print(f"\nOutput saved to: {output_file}")
        print(f"{'='*50}")
        
        return output_file
    
    def _find_email_column(self, df):
        """Auto-detect email column"""
        # Common names
        common = ['email', 'Email', 'EMAIL', 'e-mail', 'E-mail', 
                  'email_address', 'Email Address', 'mail', 'Mail']
        
        for name in common:
            if name in df.columns:
                return name
        
        # Check for columns with 'email' or 'mail'
        for col in df.columns:
            if 'email' in col.lower() or 'mail' in col.lower():
                return col
        
        # Check content
        for col in df.columns:
            sample = df[col].dropna().head(5)
            if len(sample) > 0:
                email_count = sum(1 for val in sample if '@' in str(val))
                if email_count >= len(sample) * 0.6:
                    return col
        
        # Default to first column
        return df.columns[0]
