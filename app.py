import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="COVID-19 Dashboard", layout="wide")

st.title("🌍 COVID-19 Data Dashboard")
st.markdown("Interactive analysis of global COVID-19 data")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("covid_data.csv")

# -----------------------------
# Data Cleaning
# -----------------------------
df = df.dropna()
df = df.drop_duplicates()
df.columns = df.columns.str.strip()

# -----------------------------
# Data Preprocessing
# -----------------------------
df["Confirmed"] = pd.to_numeric(df["Confirmed"])
df["Deaths"] = pd.to_numeric(df["Deaths"])
df["Recovered"] = pd.to_numeric(df["Recovered"])
df["Active"] = pd.to_numeric(df["Active"])

df["Death Rate"] = (df["Deaths"] / df["Confirmed"]) * 100
df["Recovery Rate"] = (df["Recovered"] / df["Confirmed"]) * 100

# -----------------------------
# GLOBAL SUMMARY
# -----------------------------
st.subheader("🌍 Global COVID Summary")

g1, g2, g3, g4 = st.columns(4)

g1.metric("Total Confirmed", int(df["Confirmed"].sum()))
g2.metric("Total Deaths", int(df["Deaths"].sum()))
g3.metric("Total Recovered", int(df["Recovered"].sum()))
g4.metric("Total Active", int(df["Active"].sum()))

# -----------------------------
# Sidebar Filters
# -----------------------------
st.sidebar.header("Filter Data")

country = st.sidebar.selectbox(
    "Search or Select Country",
    sorted(df["Country/Region"].unique())
)

region = st.sidebar.selectbox(
    "Select WHO Region",
    df["WHO Region"].unique()
)

chart_option = st.sidebar.selectbox(
    "Select Visualization",
    [
        "Country Statistics",
        "Cases Distribution Pie Chart",
        "Top 10 Countries",
        "WHO Region Analysis",
        "Recovery vs Death Scatter Plot",
        "Correlation Heatmap",
        "Line Chart Comparison",
        "Dataset Statistics",
        "Dataset Preview"
    ]
)

# Download dataset
st.sidebar.download_button(
    label="Download Dataset",
    data=df.to_csv(index=False),
    file_name="covid_data.csv",
    mime="text/csv"
)

country_df = df[df["Country/Region"] == country]

# -----------------------------
# Country Metrics
# -----------------------------
st.subheader(f"COVID Statistics for {country}")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Confirmed", int(country_df["Confirmed"]))
c2.metric("Deaths", int(country_df["Deaths"]))
c3.metric("Recovered", int(country_df["Recovered"]))
c4.metric("Active", int(country_df["Active"]))

# -----------------------------
# Data for Charts
# -----------------------------
data = {
    "Category": ["Confirmed", "Deaths", "Recovered", "Active"],
    "Count": [
        int(country_df["Confirmed"]),
        int(country_df["Deaths"]),
        int(country_df["Recovered"]),
        int(country_df["Active"])
    ]
}

chart_df = pd.DataFrame(data)

# -----------------------------
# Visualization Options
# -----------------------------

if chart_option == "Country Statistics":

    fig = px.bar(
        chart_df,
        x="Category",
        y="Count",
        color="Category",
        title=f"COVID Statistics for {country}"
    )

    st.plotly_chart(fig, use_container_width=True)

elif chart_option == "Cases Distribution Pie Chart":

    fig_pie = px.pie(
        chart_df,
        names="Category",
        values="Count",
        title="Cases Distribution"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

elif chart_option == "Top 10 Countries":

    top10 = df.sort_values("Confirmed", ascending=False).head(10)

    fig_top = px.bar(
        top10,
        x="Country/Region",
        y="Confirmed",
        color="WHO Region",
        title="Top 10 Countries with Highest Confirmed Cases"
    )

    st.plotly_chart(fig_top, use_container_width=True)

elif chart_option == "WHO Region Analysis":

    region_data = df.groupby("WHO Region")[["Confirmed"]].sum().reset_index()

    fig_region = px.bar(
        region_data,
        x="WHO Region",
        y="Confirmed",
        color="WHO Region",
        title="Confirmed Cases by WHO Region"
    )

    st.plotly_chart(fig_region, use_container_width=True)

elif chart_option == "Recovery vs Death Scatter Plot":

    fig_scatter = px.scatter(
        df,
        x="Recovered",
        y="Deaths",
        size="Confirmed",
        color="WHO Region",
        hover_name="Country/Region",
        title="Recovery vs Death Comparison"
    )

    st.plotly_chart(fig_scatter, use_container_width=True)

elif chart_option == "Correlation Heatmap":

    corr = df[["Confirmed","Deaths","Recovered","Active"]].corr()

    fig_heat, ax = plt.subplots()

    sns.heatmap(
        corr,
        annot=True,
        cmap="coolwarm",
        ax=ax
    )

    st.pyplot(fig_heat)

elif chart_option == "Line Chart Comparison":

    top10 = df.sort_values("Confirmed", ascending=False).head(10)

    fig_line = px.line(
        top10,
        x="Country/Region",
        y=["Confirmed","Deaths","Recovered"],
        title="Cases Comparison (Top 10 Countries)"
    )

    st.plotly_chart(fig_line, use_container_width=True)

elif chart_option == "Dataset Statistics":

    st.subheader("Dataset Statistics")
    st.write(df.describe())

elif chart_option == "Dataset Preview":

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20))