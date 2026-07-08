import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from numpy.random import randn
import seaborn as sns


st.title("Welcome to the Home Page")
st.sidebar.write('Backend Class')

df=pd.DataFrame(randn(5, 4), ['A', 'B', 'C', 'D', 'E'], ['W', 'X', 'Y', 'Z'])

with st.expander("Eng Dataset"):
    st.dataframe(df)
    col1, col2 = st.columns(2)

    with col1:
        st.bar_chart(x='W', y='Z', data=df)

    with col2:
        st.bar_chart(x='X', y='Y', data=df)
