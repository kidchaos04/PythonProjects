def validate_mapping_file(mapping_file):
    import pandas as pd

    # Check if the file is a CSV
    if not mapping_file.name.endswith('.csv'):
        return False, "File must be a CSV format."

    # Read the CSV file
    try:
        df = pd.read_csv(mapping_file)
    except Exception as e:
        return False, f"Error reading the CSV file: {str(e)}"

    # Check for required columns
    required_columns = ['ColumnA', 'ColumnB', 'ColumnC']
    if not all(col in df.columns for col in required_columns):
        return False, f"CSV must contain the following columns: {', '.join(required_columns)}"

    # Validate data types and precision
    for index, row in df.iterrows():
        column_name = row['ColumnA']
        data_type = row['ColumnB']
        precision = row['ColumnC']

        if not isinstance(column_name, str) or not column_name:
            return False, f"ColumnA at row {index + 1} must be a non-empty string."
        
        if data_type not in ['STRING', 'INTEGER', 'FLOAT', 'BOOLEAN']:
            return False, f"ColumnB at row {index + 1} must be one of the following data types: STRING, INTEGER, FLOAT, BOOLEAN."
        
        if not (isinstance(precision, int) and precision >= 0):
            return False, f"ColumnC at row {index + 1} must be a non-negative integer."

    return True, "Validation successful."