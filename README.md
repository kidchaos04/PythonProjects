# Streamlit SnowSQL Generator

This project is a Streamlit application that allows users to upload a mapping file and generates a SnowSQL script for creating a table based on the provided column names, data types, and precision.

## Project Structure

```
streamlit-snowsql-generator
├── src
│   ├── app.py
│   ├── components
│   │   ├── file_uploader.py
│   │   ├── script_generator.py
│   │   └── downloader.py
│   └── utils
│       ├── parser.py
│       └── validators.py
├── requirements.txt
└── README.md
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd streamlit-snowsql-generator
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

1. Run the Streamlit application:
   ```
   streamlit run src/app.py
   ```

2. Upload a mapping file with the following format:
   - **ColumnA**: Column names
   - **ColumnB**: Data types
   - **ColumnC**: Precision (if applicable)

3. After uploading the file, the application will generate a SnowSQL script based on the provided data.

4. You can download the generated script for use in your SnowSQL environment.

## Features

- User-friendly interface for uploading mapping files.
- Automatic generation of SnowSQL scripts based on user input.
- Download functionality for the generated scripts.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.