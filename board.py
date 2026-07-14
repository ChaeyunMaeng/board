import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

col1, col2 = st.columns([1,9])
with col1:
    st.image('dog.jpg')
with col2:
    st.header("인화여고 전자도서관 공식 안내페이지")
