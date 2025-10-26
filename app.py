import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
@st.cache_data
def load_data():
    data = pd.read_csv('netflix_titles.csv')
    return data

data = load_data()

st.title('Netflix Data Visualization Presentation')

st.header('Overview of the Dataset')
st.write(data.head())

# Visualization 1: Movies vs. TV Shows
st.header('Movies vs. TV Shows')
type_counts = data['type'].value_counts()
fig, ax = plt.subplots()
ax.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', startangle=90)
ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.title('Distribution of Content: Movies vs. TV Shows')
st.pyplot(fig)
st.write("This pie chart shows the distribution of content between Movies and TV Shows on Netflix.")

# Visualization 2: Content Distribution by Country
st.header('Content Distribution by Country (Top 10)')
# The 'country' column has missing values and multiple countries in one cell.
# Let's handle this by taking the first country listed.
country_data = data['country'].dropna().apply(lambda x: x.split(',')[0])
top_10_countries = country_data.value_counts().head(10)

fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(x=top_10_countries.index, y=top_10_countries.values, ax=ax)
plt.xticks(rotation=45)
plt.title('Top 10 Countries with Most Content')
plt.xlabel('Country')
plt.ylabel('Number of Titles')
st.pyplot(fig)
st.write("This bar chart displays the top 10 countries that produce the most content available on Netflix.")


# Visualization 3: Content Release Year
st.header('Content Release Year Distribution')
fig, ax = plt.subplots(figsize=(12, 6))
sns.histplot(data['release_year'], bins=30, kde=True, ax=ax)
plt.title('Distribution of Content by Release Year')
plt.xlabel('Release Year')
plt.ylabel('Frequency')
st.pyplot(fig)
st.write("This histogram shows the distribution of Netflix content based on its release year.")


# Visualization 4: Top 10 Directors
st.header('Top 10 Directors')
# The 'director' column has missing values and multiple directors.
# Let's handle this by taking the first director listed.
director_data = data['director'].dropna().apply(lambda x: x.split(',')[0])
top_10_directors = director_data.value_counts().head(10)

fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(x=top_10_directors.index, y=top_10_directors.values, ax=ax)
plt.xticks(rotation=45)
plt.title('Top 10 Directors on Netflix')
plt.xlabel('Director')
plt.ylabel('Number of Titles')
st.pyplot(fig)
st.write("This chart highlights the most prolific directors on the platform.")


# Visualization 5: Content Ratings
st.header('Content Ratings Distribution')
fig, ax = plt.subplots(figsize=(12, 6))
sns.countplot(y='rating', data=data, order = data['rating'].value_counts().index)
plt.title('Distribution of Content by Rating')
plt.xlabel('Number of Titles')
plt.ylabel('Rating')
st.pyplot(fig)
st.write("This chart shows the distribution of content across different ratings.")
