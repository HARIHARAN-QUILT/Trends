import streamlit as st
import pandas as pd
from pytrends.request import TrendReq

st.set_page_config(page_title="Keyword Trend Tool", layout="centered")

st.title("🔍 Keyword Trend Tool (Mini KWFinder)")

keyword = st.text_input("Enter a keyword", placeholder="e.g. instagram scraper")

country_map = {
    "Worldwide": "",
    "India": "IN",
    "United States": "US",
    "United Kingdom": "GB"
}

country = st.selectbox("Select Country", list(country_map.keys()))
timeframe = st.selectbox("Time Range", ["today 12-m", "today 5-y"])

if st.button("Analyze"):
    if not keyword:
        st.warning("Please enter a keyword")
    else:
        with st.spinner("Fetching Google Trends data..."):
            pytrends = TrendReq()
            pytrends.build_payload([keyword], timeframe=timeframe, geo=country_map[country])
            data = pytrends.interest_over_time()

            if data.empty:
                st.error("No data found")
            else:
                trend = data[keyword]
                st.line_chart(trend)

                avg_score = round(trend.mean(), 2)

                st.metric("Trend Score", avg_score)

                df = data[[keyword]].reset_index()
                df.columns = ["Date", "Trend"]

                st.dataframe(df)

                csv = df.to_csv(index=False).encode("utf-8")
                st.download_button("⬇️ Download CSV", csv, "keyword_trend.csv", "text/csv")
