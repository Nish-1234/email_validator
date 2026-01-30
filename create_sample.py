import pandas as pd

# Sample data
data = {
    'Name': ['John Doe', 'Jane Smith', 'Bob Johnson', 'Alice Williams', 'Charlie Brown'],
    'Email': ['john@gmail.com', 'jane@invalid', 'bob@company.co.uk', 'invalid.email@', 'charlie@test.com'],
    'Phone': ['1234567890', '2345678901', '3456789012', '4567890123', '5678901234']
}

df = pd.DataFrame(data)
df.to_excel('input/sample_emails.xlsx', index=False, engine='openpyxl')
print("Sample file created: input/sample_emails.xlsx")
