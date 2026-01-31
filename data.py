import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Advance Database Manager", layout="wide")

# Sidebar: Table settings
st.sidebar.header("⚙️ Database Settings")
table_name = st.sidebar.text_input("Enter Table/File Name:", value="Business_Data")
filename = f"{table_name}.xlsx"

st.title(f"📂 Manager: {table_name}")

# Layout Columns
col1, col2 = st.columns([1, 2])

# --- Column 1: Data Entry & Upload ---
with col1:
    st.subheader("📥 Input Data")
    
    # Feature 1: Manual Entry Form
    with st.form("entry_form", clear_on_submit=True):
        date = st.date_input("Date")
        name = st.text_input("Business Name")
        deal = st.selectbox("Type", ["Sales", "Purchase", "Service", "Investment"])
        amt = st.number_input("Amount", min_value=0)
        submit = st.form_submit_button("Save Entry")

    if submit:
        new_data = pd.DataFrame([[date, name, deal, amt]], 
                                columns=['Date', 'Business Name', 'Type', 'Amount'])
        if os.path.exists(filename):
            existing_df = pd.read_excel(filename)
            final_df = pd.concat([existing_df, new_data], ignore_index=True)
        else:
            final_df = new_data
        final_df.to_excel(filename, index=False)
        st.success(f"Saved to {filename}!")

    st.markdown("---")
    
    # Feature 2: Excel File Uploader
    st.subheader("📁 Upload Existing Excel")
    uploaded_file = st.file_uploader("Choose an Excel file", type="xlsx")
    if uploaded_file:
        up_df = pd.read_excel(uploaded_file)
        if st.button("Merge Uploaded File to Database"):
            if os.path.exists(filename):
                base_df = pd.read_excel(filename)
                final_df = pd.concat([base_df, up_df], ignore_index=True)
            else:
                final_df = up_df
            final_df.to_excel(filename, index=False)
            st.success("Files merged successfully!")

# --- Column 2: Live View & Search ---
with col2:
    st.subheader("📊 Database View")
    if os.path.exists(filename):
        df = pd.read_excel(filename)
        
        # Search Feature
        search = st.text_input("🔍 Search Business Name:")
        if search:
            df = df[df['Business Name'].str.contains(search, case=False, na=False)]
        
        st.dataframe(df, use_container_width=True)
        
        # Calculations
        total = df['Amount'].sum()
        st.metric(label=f"Total Volume ({table_name})", value=f"₹ {total:,}")
        
        # Download Button
        with open(filename, "rb") as f:
            st.download_button("📥 Download This Table", f, file_name=filename)
    else:
        st.info("No data found for this table name. Start by adding an entry.")