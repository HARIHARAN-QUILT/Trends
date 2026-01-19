import streamlit as st
from pytrends.request import TrendReq

st.title("Keyword Trend Tool")

keyword = st.text_input("Enter a keyword")

if keyword:
    pytrends = TrendReq()
    pytrends.build_payload([keyword], timeframe='today 12-m')
    data = pytrends.interest_over_time()

    st.line_chart(data[keyword])
