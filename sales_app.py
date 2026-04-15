import streamlit as st
import pandas as pd

# Title and description
st.title("Sales Dashboard")
st.subheader("Interactive sales summary by category")

# Hardcoded dataset
data = {
    "Product": ["Laptop", "Shirt", "Phone", "Shoes", "Tablet", "Jacket"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics", "Clothing"],
    "Sales": [80000, 2000, 50000, 3000, 40000, 3500]
}

df = pd.DataFrame(data)

# Sidebar filter
category = st.sidebar.selectbox(
    "Select Category",
    options=df["Category"].unique()
)

# Filter data
filtered_df = df[df["Category"] == category]

# Show filtered table
st.dataframe(filtered_df)

# Line chart
st.line_chart(filtered_df.set_index("Product")["Sales"])