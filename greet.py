import streamlit as st

# App title
st.title("Greeting App")

# Text input for name
name = st.text_input("Enter your name:")

# Button to trigger greeting
if st.button("Greet Me"):
    if name.strip():
        st.success(f"Hello, {name}! Nice to meet you.")
    else:
        st.warning("Please enter your name before clicking the button.")