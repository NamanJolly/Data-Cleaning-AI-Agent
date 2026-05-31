import streamlit as st
import requests
import pandas as pd
import json
from io import StringIO

FASTAPI_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI-Powered Data Cleaning", layout="wide")

st.sidebar.header("Data Source Selection")
data_source= st.sidebar.radio(
    "Select data source:",
    ["CSV/Excel", "Database Query", "API Data"],
    index=0
)

st.markdown("""
            # **AI-Powered Data Cleaning Agent**
            *Clean your data efficiently using AI-Powered Processing!*
            """)

if data_source == "CSV/Excel":
    st.subheader("Upload File for Cleaning")
    uploaded_file = st.file_uploader("Choose a CSV or Excel file", type=["csv", "xlsx"])
    
    if uploaded_file is not None:
        file_extension = uploaded_file.name.split(".")[-1]
        if file_extension == "csv":
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.write("### Original Data:")
        st.dataframe(df)
        
        if st.button("Clean Data"):
            with st.spinner("Cleaning data..."):
                files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                response = requests.post(f"{FASTAPI_URL}/clean-data", files=files)
                
                if response.status_code == 200:
                    st.subheader("Raw API Response (Debugging):")
                    st.json(response.json())
                    
                    try:
                        cleaned_data_raw = response.json()["cleaned_data"]
                        if isinstance(cleaned_data_raw, str):
                            cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
                        else:
                            cleaned_data = pd.DataFrame(cleaned_data_raw)
                        
                        st.subheader("Cleaned Data:")
                        st.dataframe(cleaned_data)
                        
                    except Exception as e:
                        st.error(f"Error parsing cleaned data: {str(e)}")
                else:
                    st.error(f"Error from API: {response.status_code} - {response.text}")
                    
elif data_source == "Database Query":
    st.subheader("Enter Database Query")
    db_url = st.text_input("Database Connection URL: ","postgresql://user:pass@host:port/dbname")
    query = st.text_area("SQL Query to fetch data:", "SELECT * FROM my_table")
    
    if st.button("Clean Database Data"):
        with st.spinner("Cleaning database data..."):
            response=requests.post(f"{FASTAPI_URL}/clean-db", json={"db_url": db_url, "query": query})
            
            if response.status_code == 200:
                st.subheader("Raw API Response (Debugging):")
                st.json(response.json())
                
                try:
                    cleaned_data_raw = response.json()["cleaned_data"]
                    if isinstance(cleaned_data_raw, str):
                        cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
                    else:
                        cleaned_data = pd.DataFrame(cleaned_data_raw)
                    
                    st.subheader("Cleaned Database Data:")
                    st.dataframe(cleaned_data)
                    
                except Exception as e:
                    st.error(f"Error parsing cleaned data: {str(e)}")
            else:
                st.error(f"Error from API: {response.status_code} - {response.text}")

elif data_source == "API Data":
    st.subheader("Fetch Data from API")
    api_url = st.text_input("Enter API Endpoint:", "https://jsonplaceholder.typicode.com/posts")
    
    if st.button("Clean API Data"):
        with st.spinner("Cleaning API data..."):
            response = requests.post(f"{FASTAPI_URL}/clean-api", json={"api_url": api_url})
            
            if response.status_code == 200:
                st.subheader("Raw API Response (Debugging):")
                st.json(response.json())
                
                try:
                    cleaned_data_raw = response.json()["cleaned_data"]
                    if isinstance(cleaned_data_raw, str):
                        cleaned_data = pd.DataFrame(json.loads(cleaned_data_raw))
                    else:
                        cleaned_data = pd.DataFrame(cleaned_data_raw)
                    
                    st.subheader("Cleaned API Data:")
                    st.dataframe(cleaned_data)
                    
                except Exception as e:
                    st.error(f"Error parsing cleaned data: {str(e)}")
            else:
                st.error(f"Error from API: {response.status_code} - {response.text}")
                
st.markdown("""
    ---
    *Built with **Streamlit + FastAPI + AI** for automated data cleaning
""")