import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Smart Analytics Tool")

st.write("Upload a CSV file for analysis")

uploaded_file = st.file_uploader(
    "Choose a CSV File",
    type=["csv"]
)

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Dataset Preview
    st.header("Dataset Preview")
    st.dataframe(df.head())

    # Dataset Shape
    st.header("Dataset Information")

    st.write("Rows and Columns")
    st.write(df.shape)

    # Missing Values
    st.header("Missing Value Analysis")

    st.write(df.isnull().sum())

    # Statistical Summary
    st.header("Statistical Summary")

    st.write(df.describe())

    # Numeric Columns
    numeric_cols = df.select_dtypes(
        include="number"
    ).columns

    # Histogram
    st.header("Histogram")

    hist_col = st.selectbox(
        "Select Column",
        numeric_cols
    )

    fig = px.histogram(
        df,
        x=hist_col
    )

    st.plotly_chart(fig)

    # Scatter Plot
    st.header("Scatter Plot")

    x_col = st.selectbox(
        "Select X Column",
        numeric_cols
    )

    y_col = st.selectbox(
        "Select Y Column",
        numeric_cols
    )

    fig = px.scatter(
        df,
        x=x_col,
        y=y_col
    )

    st.plotly_chart(fig)

    # Box Plot
    st.header("Box Plot")

    box_col = st.selectbox(
        "Select Box Column",
        numeric_cols
    )

    fig = px.box(
        df,
        y=box_col
    )

    st.plotly_chart(fig)

    # Correlation Heatmap
    st.header("Correlation Matrix")

    corr = df[numeric_cols].corr()

    fig = px.imshow(
        corr,
        text_auto=True
    )

    st.plotly_chart(fig)