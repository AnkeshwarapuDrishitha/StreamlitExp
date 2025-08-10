import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
st.set_page_config(page_title="Dashboard")
#sidebar
st.sidebar.title("Upload csv data")
uploaded_file=st.sidebar.file_uploader("choose a csv file",type="csv")
st.title("Dashboard for csv")
if uploaded_file:
    df=pd.read_csv(uploaded_file)
    st.success("file succesfully uploaded")
    st.subheader("data view")
    st.dataframe(df.head())
#plot
    st.subheader("histogram")
    numeric_col=df.select_dtypes(include=['float64','int64']).columns.tolist()
    selected_col=st.selectbox("select one",numeric_col)
    fig,axis=plt.subplots()
    df[selected_col].hist(bins=20,ax=axis)
    axis.set_xlabel=(selected_col)
    axis.set_ylabel=("Frequency")
    st.pyplot(fig)