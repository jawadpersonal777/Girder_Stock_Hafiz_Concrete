# girders_app.py

import streamlit as st
from stack import GirderStack
import pandas as pd

# Girder Sizes
girder_sizes = [
    # 4 × 10 Girders
    "4' × 10\" × 10'-0\"",
    "4' × 10\" × 10'-6\"",
    "4' × 10\" × 11'-0\"",
    "4' × 10\" × 11'-6\"",
    "4' × 10\" × 12'-0\"",
    "4' × 10\" × 12'-6\"",
    "4' × 10\" × 13'-0\"",
    "4' × 10\" × 13'-6\"",
    "4' × 10\" × 14'-0\"",
    "4' × 10\" × 14'-6\"",
    "4' × 10\" × 15'-0\"",
    "4' × 10\" × 15'-6\"",
    "4' × 10\" × 16'-0\"",
    "4' × 10\" × 17'-0\"",
    "4' × 10\" × 18'-0\"",
    # 5 × 13 Girders
    "5' × 13\" × 19'-0\"",
    "5' × 13\" × 20'-0\"",
    "5' × 13\" × 21'-0\"",
    "5' × 13\" × 22'-0\"",
    "5' × 13\" × 23'-0\"",
    "5' × 13\" × 24'-0\"",
]

# Persistent state
if "girder_stack" not in st.session_state:
    st.session_state.girder_stack = GirderStack(sizes=girder_sizes)

stack = st.session_state.girder_stack

st.title("🏗️ Girder Stock Management")

tab1, tab2, tab3 = st.tabs(["📥 Add Girders", "🗑️ Remove Girders", "📊 View Stock"])

# --- Add Girders ---
with tab1:
    st.header("Add Girders")
    size = st.selectbox("Select girder size", girder_sizes)
    qty = st.number_input("How many girders to add?", min_value=1, step=1)
    if st.button("Add"):
        msg = stack.add_girder(size, qty)
        st.success(msg)

# --- Remove Girders ---
with tab2:
    st.header("Remove Girders")
    size = st.selectbox("Select girder size", girder_sizes, key="remove_size")
    qty = st.number_input("How many girders to remove?", min_value=1, step=1, key="remove_qty")
    if st.button("Remove"):
        msg = stack.remove_girder(size, qty)
        if "Removed" in msg:
            st.success(msg)
        else:
            st.error(msg)

# --- View Stock ---
with tab3:
    st.header("Current Stock")

    stock = stack.get_stock()
    df = pd.DataFrame({
        "Girder Size": list(stock.keys()),
        "Number of Girders": list(stock.values())
    })
    df.index = df.index + 1
    st.table(df)
