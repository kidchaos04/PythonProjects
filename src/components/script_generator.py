import pandas as pd
def generate_snowsql_script(mapping_data):
    script_lines = []
    script_lines.append("CREATE TABLE your_table_name (")
    
    for index, row in mapping_data.iterrows():
        column_name = row['ColumnA']
        data_type = row['ColumnB']
        precision = row['ColumnC']
        
        if precision and pd.notna(precision):
            script_lines.append(f"    {column_name} {data_type}({precision}),")
        else:
            script_lines.append(f"    {column_name} {data_type},")
    
    # Remove the last comma and add closing parenthesis
    script_lines[-1] = script_lines[-1][:-1]  # Remove the last comma
    script_lines.append(");")
    
    return "\n".join(script_lines)