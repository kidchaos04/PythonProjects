def download_file(content, filename):
    import streamlit as st
    import base64

    b64 = base64.b64encode(content.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="{filename}">Download SnowSQL Script</a>'
    st.markdown(href, unsafe_allow_html=True)