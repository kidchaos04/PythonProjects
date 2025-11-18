def file_uploader():
    import streamlit as st
    import pandas as pd

    st.title("SnowSQL Table Creator")

    uploaded_file = st.file_uploader("Upload your mapping file (CSV)", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

        if 'ColumnA' in df.columns and 'ColumnB' in df.columns and 'ColumnC' in df.columns:
            st.success("File uploaded successfully!")
            st.write("Preview of the uploaded file:")
            st.dataframe(df)

            return df
        else:
            st.error("The uploaded file must contain 'ColumnA', 'ColumnB', and 'ColumnC'.")