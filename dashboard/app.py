import streamlit as st
import pandas as pd

st.title("YC Hiring Signals – Growth Dashboard")

df = pd.read_csv("weekly_signals.csv")

st.subheader("Top Growth Targets This Week")
st.dataframe(df)

st.bar_chart(df.set_index("company")["growth_score"])
