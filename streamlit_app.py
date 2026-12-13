
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="My Application",
    page_icon="🚀",
    layout="wide"
)

# Application heading
st.title("Welcome to My Application")
st.write("Your Streamlit application is running successfully!")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.selectbox(
    "Choose a page",
    ["Home", "About", "Contact"]
)

if page == "Home":
    st.header("Home Page")
    st.write("Welcome to the home page.")

elif page == "About":
    st.header("About Us")
    st.write("This is an application built with Python and Streamlit.")

elif page == "Contact":
    st.header("Contact Us")
    name = st.text_input("Your name")
    message = st.text_area("Your message")

    if st.button("Submit"):
        if name and message:
            st.success(f"Thank you, {name}! Your message has been received.")
        else:
            st.warning("Please enter your name and message.")
