import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import os

st.set_page_config(page_title="Telangana Clothes Demand & Supply", layout="wide")

st.title("👗 Telangana Monthly Clothes Demand vs Supply")

# Sidebar: Upload file
uploaded_file = st.sidebar.file_uploader("📤 C:\\amma\\telangana_sales.csv", type=["csv", "xlsx"])

# Load dataset
@st.cache_data
def load_data(file):
    if file.name.endswith('.csv'):
        return pd.read_csv(file)
    else:
        return pd.read_excel(file, engine='openpyxl')

# Default sample dataset
def default_data():
    return pd.DataFrame({
        'Month': ['January', 'February', 'March', 'April', 'May', 'June',
                  'July', 'August', 'September', 'October', 'November', 'December'],
        'Demand': [1200, 1100, 1500, 1300, 1250, 1400, 1600, 1700, 1550, 1450, 1350, 1500],
        'Supply': [1000, 1150, 1400, 1200, 1300, 1350, 1650, 1600, 1500, 1500, 1400, 1550],
        'Brand': ['Zara', 'Max', 'Max', 'Zara', 'H&M', 'Zara', 'Max', 'Zara', 'H&M', 'H&M', 'Max', 'Zara'],
        'Rating': [4.2, 4.0, 3.5, 4.5, 3.8, 4.3, 3.9, 4.1, 4.4, 4.0, 3.7, 4.2]
    })

# Load user or sample data
df = load_data(uploaded_file) if uploaded_file else default_data()

# Process columns
df['Difference'] = df['Supply'] - df['Demand']
df['Status'] = df['Difference'].apply(lambda x: 'Surplus' if x >= 0 else 'Shortage')

# Fix month order
month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
df['Month'] = pd.Categorical(df['Month'], categories=month_order, ordered=True)
df.sort_values('Month', inplace=True)

# Filters
with st.sidebar:
    st.markdown("### 🧵 Filters")

    if 'Brand' in df.columns:
        brands = st.multiselect("Filter by Brand", options=df['Brand'].unique())
        if brands:
            df = df[df['Brand'].isin(brands)]

    if 'Rating' in df.columns:
        min_rating, max_rating = st.slider("Select Rating Range", 0.0, 5.0, (3.0, 5.0), 0.1)
        df = df[df['Rating'].between(min_rating, max_rating)]

# Show data
if st.checkbox("🧾 Show raw data"):
    st.dataframe(df)

# Highlights
col1, col2 = st.columns(2)
with col1:
    st.info(f"📌 Highest Demand in **{df.loc[df['Demand'].idxmax(), 'Month']}**")
with col2:
    st.info(f"📌 Highest Supply in **{df.loc[df['Supply'].idxmax(), 'Month']}**")

# Bar Chart
st.subheader("📊 Demand vs Supply Bar Chart")
fig_bar, ax = plt.subplots(figsize=(12, 5))
ax.bar(df['Month'], df['Demand'], label='Demand', alpha=0.7)
ax.bar(df['Month'], df['Supply'], label='Supply', alpha=0.7)
ax.set_ylabel("Clothes Count")
ax.set_title("Monthly Demand and Supply")
ax.legend()
plt.xticks(rotation=45)
st.pyplot(fig_bar)

# Line Chart
st.subheader("📈 Demand and Supply Trends")
fig_line, ax = plt.subplots(figsize=(12, 5))
sns.lineplot(data=df, x='Month', y='Demand', marker='o', label='Demand', ax=ax)
sns.lineplot(data=df, x='Month', y='Supply', marker='o', label='Supply', ax=ax)
ax.set_ylabel("Clothes Count")
ax.set_title("Monthly Trend")
plt.xticks(rotation=45)
st.pyplot(fig_line)

# Plotly Interactive Chart
st.subheader("📉 Interactive Plotly Chart")
fig_plotly = px.line(df, x='Month', y=['Demand', 'Supply'], markers=True, title="Interactive Demand vs Supply")
st.plotly_chart(fig_plotly, use_container_width=True)

# Surplus vs Shortage Pie
st.subheader("📦 Surplus vs Shortage Overview")
status_count = df['Status'].value_counts()
fig_pie = px.pie(names=status_count.index, values=status_count.values, title="Monthly Status")
st.plotly_chart(fig_pie, use_container_width=True)


import os

search_brand = st.text_input("🔍 Enter brand to view image")
if search_brand:
    img_path = os.path.join("images", f"{search_brand}.jpg")
    st.write(f"Looking for: {'C:\\amma\\Zara.jpg'}")
 # ✅ Debug line
    if os.path.exists(img_path):
        st.image(img_path, caption=search_brand, use_container_width=True)

    else:
        st.error("🚫 Image not found.")
