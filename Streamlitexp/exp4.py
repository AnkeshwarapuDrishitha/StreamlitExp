import pandas as pd 
import streamlit as st
#import matplotlib.pyplot as plt
import json
st.set_page_config(page_title="reading json")
st.sidebar.title("upload json file")
uploaded_file=st.sidebar.file_uploader("upload json format",type="json")
if uploaded_file:
    st.success("file uploaded")
    data=json.load(uploaded_file)
    df=pd.DataFrame(data)
    st.success("convert to df")
    st.dataframe(df)
    numeric_col=df.select_dtypes(include=["float64","int64"]).columns
    if not numeric_col.empty:
        st.subheader("summary of subjects")
        st.write(df[numeric_col].mean())
        st.bar_chart(df[numeric_col].mean())
