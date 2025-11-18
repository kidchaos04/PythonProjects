def parse_mapping_file(uploaded_file):
    import pandas as pd

    # Read the uploaded file into a DataFrame
    df = pd.read_csv(uploaded_file)

    # Validate the required columns
    required_columns = ['ColumnA', 'ColumnB', 'ColumnC']
    if not all(col in df.columns for col in required_columns):
        raise ValueError(f"Uploaded file must contain the following columns: {required_columns}")

    # Extract column names, data types, and precision
    column_names = df['ColumnA'].tolist()
    data_types = df['ColumnB'].tolist()
    precision = df['ColumnC'].tolist()

    return column_names, data_types, precision