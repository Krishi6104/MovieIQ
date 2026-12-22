import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import ast
import joblib

st.title("MovieIQ – Movie Analysis Dashboard")

st.write("Explore movie data and discover insights about movie success.")

df = pd.read_csv("movies.csv")

# Extract primary genre from genres column
def get_primary_genre(value):
    if pd.isna(value):
        return None

    if isinstance(value, str):
        try:
            value = ast.literal_eval(value)
        except (ValueError, SyntaxError):
            return None

    if isinstance(value, list) and len(value) > 0:
        if isinstance(value[0], dict):
            return value[0].get('name')

    return None

df['primary_genre'] = df['genres'].apply(get_primary_genre)

st.write("Total Movies:", len(df))
st.dataframe(df.head())

# Sidebar filters

st.sidebar.header("Movie Filters")

# Genre filter
genre = st.sidebar.selectbox(
    "Select Genre",
    ["All"] + sorted(df['primary_genre'].dropna().unique().tolist())
)

# Minimum vote average filter
min_vote = st.sidebar.slider(
    "Minimum Vote Average",
    min_value=0.0,
    max_value=10.0,
    value=0.0,
    step=0.5
)

# Apply filters
filtered_df = df.copy()

# Apply genre filter
if genre != "All":
    filtered_df = filtered_df[filtered_df['primary_genre'] == genre]

# Apply minimum vote average filter
filtered_df = filtered_df[filtered_df['vote_average'] >= min_vote]

# Display filtered movies
st.subheader("Filtered Movies")

st.write("Total Movies:", len(filtered_df))

st.dataframe(filtered_df)

# Display EDA charts
st.subheader("Exploratory Data Analysis")

# Budget vs Revenue
fig, ax = plt.subplots()
ax.scatter(df['budget'], df['revenue'])
ax.set_xlabel("Budget")
ax.set_ylabel("Revenue")
ax.set_title("Budget vs Revenue")
st.pyplot(fig)

# Display statistical test results
st.subheader("Statistical Testing Results")

st.write("T-Test P-value:", 0.03908)
st.write("Chi-Square P-value:", 0.98807)








