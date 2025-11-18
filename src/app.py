import streamlit as st
import pandas as pd
from components.file_uploader import file_uploader as upload_file
from components.script_generator import generate_snowsql_script
from components.downloader import download_file

def main():
    st.title("SnowSQL Table Creator")
    st.write("Upload a mapping file with ColumnA as column names, ColumnB as data types, and ColumnC as precision.")

    # File uploader
    mapping_file = upload_file()

    if mapping_file is not None:
        # Read the uploaded file
        df = pd.read_csv(mapping_file)

        # Validate the uploaded file
        if validate_mapping_file(df):
            # Generate SnowSQL script
            snowsql_script = generate_snowsql_script(df)

            # Display the generated script
            st.subheader("Generated SnowSQL Script:")
            st.code(snowsql_script, language='sql')

            # Download button
            download_file(snowsql_script, "create_table_script.sql")
        else:
            st.error("The uploaded file does not meet the required format.")

def validate_mapping_file(df):
    required_columns = ['ColumnA', 'ColumnB', 'ColumnC']
    return all(col in df.columns for col in required_columns)

if __name__ == "__main__":
    main()