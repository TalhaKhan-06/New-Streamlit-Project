import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Data Visualizer", layout="wide")
st.title("Data Visualizer")

file = st.file_uploader("Upload a dataset", type=["csv", "xlsx"])
if file is None:
    st.info("Upload a CSV or Excel file to start.")
    st.stop()

try:
    df = pd.read_csv(file) if file.name.lower().endswith(".csv") else pd.read_excel(file)
except Exception as e:
    st.error(f"Could not read the file: {e}")
    st.stop()

st.subheader("Preview")
st.dataframe(df.head())

columns = df.columns.tolist()
numeric = df.select_dtypes("number").columns.tolist()

st.sidebar.header("Chart settings")
chart = st.sidebar.selectbox(
    "Chart type", ["Bar", "Line", "Scatter", "Histogram", "Box", "Pie"]
)
x = st.sidebar.selectbox("Names" if chart == "Pie" else "X axis", columns)

y = None
if chart != "Histogram":
    if not numeric:
        st.warning("This chart needs a numeric column. Try Histogram instead.")
        st.stop()
    y = st.sidebar.selectbox("Values" if chart == "Pie" else "Y axis", numeric)

try:
    if chart == "Bar":
        # each bar is the total of Y for that X value
        data = df.groupby(x, as_index=False)[y].sum()
        fig = px.bar(data, x=x, y=y)
    elif chart == "Line":
        fig = px.line(df.sort_values(x), x=x, y=y)
    elif chart == "Scatter":
        fig = px.scatter(df, x=x, y=y)
    elif chart == "Histogram":
        fig = px.histogram(df, x=x)
    elif chart == "Box":
        fig = px.box(df, x=x, y=y)
    else:
        fig = px.pie(df, names=x, values=y)

    st.plotly_chart(fig)
except Exception as e:
    st.error(f"Could not draw this chart with these columns: {e}")