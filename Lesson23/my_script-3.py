import pandas as pd
import streamlit as st
import plotly.express as px
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "Advertising_F.csv")

st.title("Advertising Effectiveness")

st.sidebar.header("Filters")
x_var = st.sidebar.selectbox("X axis", ["TV", "radio", "newspaper"])

fig_scatter = px.scatter(
    df,
    x=x_var,
    y='sales',
    labels={'TV': 'TV Ad Spend', 'radio': 'Radio Ad Spend', 'newspaper': 'Newspaper Ad Spend'}
)
st.plotly_chart(fig_scatter)

sales_per_city = df.groupby('City')['sales'].sum().reset_index()
fig_bar = px.bar(sales_per_city, x='City', y='sales', title='Total Sales by City')
st.plotly_chart(fig_bar)

st.dataframe(df)
