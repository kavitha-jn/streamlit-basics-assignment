import streamlit as st
import pandas as pd

# --- Configuration ---
st.set_page_config(page_title="Sales Summary", layout="centered")

# --- Task 1: Build the App ---
st.title("Sales Summary Dashboard")
st.subheader("Interactive Sales Data Analysis")

# Hardcoded pandas DataFrame (6 rows, 3 columns)
data = {
    'Product': ['Laptop', 'Mouse', 'Monitor', 'Keyboard', 'Desk Lamp', 'Webcam'],
    'Category': ['Electronics', 'Accessories', 'Electronics', 'Accessories', 'Furniture', 'Electronics'],
    'Sales': [1200, 45, 350, 85, 60, 110]
}
df = pd.DataFrame(data)

# --- Task 2: Add a Sidebar ---
# Moving the filter to the sidebar
st.sidebar.header("Filter Options")
categories = df['Category'].unique()
selected_category = st.sidebar.selectbox("Select Category", options=categories)

# Filter logic
filtered_df = df[df['Category'] == selected_category]

# --- Main Content Area ---
# Displays the filtered table
st.write(f"### Results for {selected_category}")
st.dataframe(filtered_df, use_container_width=True)

# Displays a line chart of Sales values
# We use Product as the index so it shows on the X-axis
st.write("### Sales Trend")
chart_data = filtered_df.set_index('Product')['Sales']
st.line_chart(chart_data)
