import streamlit as st
import pandas as pd

st.title('AWS Fault Tracker - Summary Dashboard (Local)')
st.write('Upload a CSV exported from S3 summary to visualize outage counts and details.')

uploaded = st.file_uploader('Upload summary CSV', type=['csv'])
if uploaded is not None:
    df = pd.read_csv(uploaded, header=None, names=['title','pubDate'])
    st.write(df.head())
    st.write('Count by title:')
    st.write(df['title'].value_counts().head(20))