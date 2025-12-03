import streamlit as st
import pandas as pd

st.title("Simple Dashboard")

df = pd.DataFrame({"A": [1,4,3], "B": [4,5,6]})
st.line_chart(df)
